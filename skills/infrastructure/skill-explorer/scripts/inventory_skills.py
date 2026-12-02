#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""inventory_skills.py — erhebt das lokale Skill-Inventar (Fähigkeiten, Abhängigkeiten, Ressourcen).

Deterministisches Fundament für den Audit-Modus. Scannt einen oder mehrere Skill-Roots,
liest pro Skill das SKILL.md/skill.md-Frontmatter (name, description, tags, dependencies,
version, status, category) und erfasst die gebündelten Ressourcen (scripts/ references/ assets/).
Markiert jeden Skill als editierbar (user) oder read-only (plugin/extern).

Survey != Mutation: dieses Skript LIEST nur und schreibt höchstens die JSON-Ausgabe.

Aufruf (Windows: PYTHONIOENCODING=utf-8 setzen):
    PYTHONIOENCODING=utf-8 python inventory_skills.py [--roots DIR[,DIR...]]
        [--include-plugins] [--out inventory.json] [--pretty]

Ohne --roots wird ~/.claude/skills gescannt. Mit --include-plugins werden zusätzlich
Plugin-Cache-Skills (read-only) erfasst, damit sie im Cluster-Survey auftauchen.
"""
from __future__ import annotations

import argparse
import ast
import json
import os
import re
import sys
from pathlib import Path

# Drittanbieter-Skills, die per Policy NICHT in die <skills library> gehören
# (Spiegel von the skill-sync script EXTERNAL_ONLY_SKILLS). Werden als source="external" markiert.
EXTERNAL_ONLY = {
    "playwright-cli", "defuddle", "json-canvas", "obsidian-bases", "obsidian-cli",
    "obsidian-markdown", "context7-cli", "context7-mcp", "find-docs",
    "excalidraw-diagram", "notebooklm",
}
# BACH-interne Skills (Spiegel von the skill-sync script SKIP_SKILLS) — system-gebunden.
BACH_SKILLS = {"bach", "bach-experts", "bach-services", "bach-workflows"}


def find_skill_file(skill_dir: Path) -> Path | None:
    """SKILL.md case-insensitiv finden (manche Skills nutzen skill.md)."""
    for entry in skill_dir.iterdir():
        if entry.is_file() and entry.name.lower() == "skill.md":
            return entry
    return None


def split_frontmatter(text: str) -> tuple[str, str]:
    """Trennt YAML-Frontmatter (zwischen den ersten beiden ---) vom Body."""
    if text.lstrip().startswith("---"):
        # auf das erste --- normalisieren
        start = text.index("---")
        rest = text[start + 3:]
        end = rest.find("\n---")
        if end != -1:
            return rest[:end], rest[end + 4:]
    return "", text


def _parse_yaml_scalar(val: str):
    val = val.strip()
    if val.startswith("[") and val.endswith("]"):
        inner = val[1:-1].strip()
        return [x.strip().strip("'\"") for x in inner.split(",") if x.strip()]
    if val.lower() == "true":
        return True
    if val.lower() == "false":
        return False
    if val.lower() in ("null", "~"):
        return None
    return val.strip("'\"")


def parse_frontmatter(fm: str) -> dict:
    """Leichter YAML-Parser für die hier genutzten Felder (stdlib, kein PyYAML).

    Unterstützt: einfache key: value, folded scalars (>, |), inline-Listen [a, b],
    Block-Listen (- item) und beliebig geschachtelte Blöcke wie metadata:/dependencies:.
    """
    lines = fm.splitlines()
    n = len(lines)

    def indent_of(s: str) -> int:
        return len(s) - len(s.lstrip(" "))

    def parse_block(start_idx: int, min_indent: int):
        mapping: dict = {}
        block_list: list = []
        i = start_idx
        while i < n:
            raw = lines[i]
            stripped = raw.strip()
            if not stripped or stripped.startswith("#"):
                i += 1
                continue
            ind = indent_of(raw)
            if ind < min_indent:
                break
            if stripped.startswith("- "):
                block_list.append(stripped[2:].strip().strip("'\""))
                i += 1
                continue
            if ":" not in stripped:
                i += 1
                continue
            key, _, val = stripped.partition(":")
            key, val = key.strip(), val.strip()
            if val in (">", "|", ">-", "|-", ">+", "|+"):
                buf = []
                i += 1
                while i < n and (not lines[i].strip() or indent_of(lines[i]) > ind):
                    if lines[i].strip():
                        buf.append(lines[i].strip())
                    i += 1
                mapping[key] = " ".join(buf).strip()
                continue
            if val == "":
                sub, i = parse_block(i + 1, ind + 1)
                mapping[key] = sub
                continue
            mapping[key] = _parse_yaml_scalar(val)
            i += 1
        return (block_list if block_list and not mapping else mapping), i

    parsed, _ = parse_block(0, 0)
    return parsed if isinstance(parsed, dict) else {}


TOP_LEVEL_STANDARD_FIELDS = frozenset({"name", "description", "license", "compatibility", "allowed-tools"})


def resolve_frontmatter_fields(fm: dict) -> dict:
    """Resolve `metadata:` fields with top-level fallback (standard fields stay top-level first)."""
    resolved = dict(fm)
    meta = fm.get("metadata")
    if not isinstance(meta, dict):
        return resolved
    for key, val in meta.items():
        if val in (None, ""):
            continue
        if key in TOP_LEVEL_STANDARD_FIELDS:
            if resolved.get(key) in (None, ""):
                resolved[key] = val
        else:
            resolved[key] = val
    return resolved


def body_headings(body: str) -> list[str]:
    """H2-Überschriften als grobe Fähigkeits-Hinweise."""
    return [m.strip() for m in re.findall(r"^##\s+(.+?)\s*$", body, flags=re.MULTILINE)][:25]


def list_resources(skill_dir: Path) -> dict:
    res = {"scripts": [], "references": [], "assets": []}
    for sub in res:
        d = skill_dir / sub
        if d.is_dir():
            res[sub] = sorted(
                str(p.relative_to(skill_dir)).replace(os.sep, "/")
                for p in d.rglob("*") if p.is_file()
            )
    return res


def classify_source(skill_name: str, root: Path) -> str:
    rp = str(root).lower().replace("\\", "/")
    if "plugins/cache" in rp or "/plugins/" in rp:
        return "plugin"
    if skill_name in EXTERNAL_ONLY:
        return "external"
    if skill_name in BACH_SKILLS:
        return "bach"
    return "user"


def normalize_dependencies(raw: object) -> dict[str, list[str]]:
    """Normalize current and legacy dependency frontmatter without crashing.

    Older skills may contain a Python-repr or JSON object on one line instead of
    a YAML mapping. Inventory is a read-only survey, so malformed legacy values
    degrade to an empty dependency set rather than aborting the whole scan.
    """
    parsed: object = raw
    if isinstance(raw, str):
        text = raw.strip()
        parsed = {}
        if text:
            for loader in (json.loads, ast.literal_eval):
                try:
                    candidate = loader(text)
                except (ValueError, SyntaxError, json.JSONDecodeError):
                    continue
                if isinstance(candidate, dict):
                    parsed = candidate
                    break
    elif isinstance(raw, list):
        parsed = {"_list": raw}

    if not isinstance(parsed, dict):
        parsed = {}

    normalized: dict[str, list[str]] = {}
    for key in ("tools", "services", "protocols", "python"):
        value = parsed.get(key, [])
        if value is None:
            normalized[key] = []
        elif isinstance(value, list):
            normalized[key] = [str(item) for item in value]
        elif isinstance(value, (tuple, set)):
            normalized[key] = [str(item) for item in value]
        else:
            normalized[key] = [str(value)]
    return normalized


def inventory_root(root: Path) -> list[dict]:
    out = []
    if not root.is_dir():
        return out
    for skill_dir in sorted(p for p in root.iterdir() if p.is_dir()):
        sf = find_skill_file(skill_dir)
        if not sf:
            continue
        try:
            text = sf.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        fm_raw, body = split_frontmatter(text)
        fm = resolve_frontmatter_fields(parse_frontmatter(fm_raw))
        name = fm.get("name") or skill_dir.name
        source = classify_source(skill_dir.name, root)
        deps = normalize_dependencies(fm.get("dependencies") or {})
        res = list_resources(skill_dir)
        out.append({
            "dir": skill_dir.name,
            "name": name,
            "path": str(sf),
            "source": source,
            "editable": source == "user",  # nur user-eigene Skills dürfen mutiert werden
            "version": fm.get("version"),
            "status": fm.get("status"),
            "category": fm.get("category"),
            "tags": fm.get("tags") or [],
            "description": fm.get("description") or "",
            "dependencies": deps,
            "resources": res,
            "has_scripts": bool(res["scripts"]),
            "has_references": bool(res["references"]),
            "has_assets": bool(res["assets"]),
            "headings": body_headings(body),
            "body_words": len(body.split()),
        })
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Skill-Inventar erheben (read-only).")
    ap.add_argument("--roots", default=None,
                    help="Komma-getrennte Skill-Roots. Default: ~/.claude/skills")
    ap.add_argument("--include-plugins", action="store_true",
                    help="Plugin-Cache-Skills (read-only) zusätzlich erfassen.")
    ap.add_argument("--out", default=None, help="JSON-Ausgabedatei (sonst stdout).")
    ap.add_argument("--pretty", action="store_true", help="Eingerücktes JSON.")
    args = ap.parse_args()

    home = Path.home()
    roots: list[Path] = []
    if args.roots:
        roots = [Path(os.path.expanduser(r.strip())) for r in args.roots.split(",") if r.strip()]
    else:
        roots = [home / ".claude" / "skills"]
        if args.include_plugins:
            cache = home / ".claude" / "plugins" / "cache"
            if cache.is_dir():
                # alle skills/-Unterordner der Plugins einsammeln
                for skills_dir in cache.rglob("skills"):
                    if skills_dir.is_dir():
                        roots.append(skills_dir)

    skills = []
    seen = set()
    for root in roots:
        for entry in inventory_root(root):
            key = (entry["dir"], entry["source"])
            if key in seen:
                continue
            seen.add(key)
            skills.append(entry)

    result = {
        "roots": [str(r) for r in roots],
        "count": len(skills),
        "by_source": {s: sum(1 for x in skills if x["source"] == s)
                      for s in sorted({x["source"] for x in skills})},
        "skills": sorted(skills, key=lambda x: (x["source"], x["dir"])),
    }
    payload = json.dumps(result, ensure_ascii=False, indent=2 if args.pretty else None)
    if args.out:
        Path(args.out).write_text(payload, encoding="utf-8")
        print(f"[inventory] {len(skills)} Skills -> {args.out}")
    else:
        sys.stdout.write(payload + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
