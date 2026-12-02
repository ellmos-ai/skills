#!/usr/bin/env python3
"""Prüft SKILL*.md-Frontmatter auf die zwei bekannten YAML-Bruchmuster + Pflichtfelder.

WARUM ES DIESES GATE GIBT
--------------------------
Am 2026-09-27 wurde entdeckt, dass 279 `SKILL*.md`-Dateien ein Frontmatter
hatten, das ein YAML-Parser nicht lesen konnte -- meist eine unquotierte
`description:` mit einem ": " im Fliesstext (YAML liest das als neue
Mapping-Zeile) oder ein `description: >`-Faltblock, dessen Fortsetzungszeilen
die Einrueckung verloren hatten (vermutlich durch einen Batch-Uebersetzer/
Zeilenumbruch-Skript). 11 der betroffenen Skills waren bereits deployt und
warfen in Claude Code den Laufzeitfehler
`Error in user YAML: mapping values are not allowed in this context`.
Weder `language_gate.py` (prueft die SPRACHE des Bodys) noch `skill_tester.py`
(prueft PFLICHTFELDER ueber eine tolerante Regex, nicht ueber einen echten
Parse) haben einen kaputten Parse jemals VOR der Laufzeit erkannt.

KEIN YAML-PARSER, ABSICHTLICH
------------------------------
Dieses Repo ist bewusst zero-dependency (kein Eintrag in pyproject.toml,
mehrere Skills werben aktiv damit) -- ein erster Entwurf importierte PyYAML
und brach die CI, weil `pip install ruff pytest` in tests.yml kein PyYAML
mitbringt. Statt einer Fremdabhaengigkeit prueft dieses Skript stdlib-only
gezielt genau die Struktur, die alle ~1060 echten Frontmatter-Bloecke dieses
Repos tatsaechlich brauchen (flache `schluessel: wert`-Paare, gequotete oder
blanke Skalare, `>`/`|`-Faltbloecke, `[...]`/`{...}`-Inline-Collections) und
die zwei oben beschriebenen Bruchmuster. Es ist keine vollstaendige
YAML-Engine und erkennt keine beliebige Fehlform -- fuer diesen Zweck reicht
das nicht, war aber auch nie das Ziel.

Dieses Skript ist bewusst wiederverwendbar an drei Stellen gedacht (Ticket
T-20260927-518399776, Nutzerwunsch): (1) als CI-/Pre-Commit-Gate in diesem
Repo, (2) als Vorabpruefung in `skill_sync.py deploy` (OneDrive-Mirror,
bricht das Deployment eines kaputten Skills ab statt ihn live zu schalten),
(3) als Pruefschritt im Skill `repo-publish-check`.

Aufruf:
    PYTHONIOENCODING=utf-8 python testing/skill_frontmatter_gate.py
        Nur pruefen. Exit 0 = jede SKILL*.md-Frontmatter ist frei von den
        beiden bekannten Bruchmustern und hat die Pflichtfelder `name` und
        `description`.
    PYTHONIOENCODING=utf-8 python testing/skill_frontmatter_gate.py --fix
        Quotet zusaetzlich mechanisch (json.dumps) jede unquotierte
        description mit einem problematischen Wert und fasst kaputte
        `description: >`-Bloecke zu einer Zeile zusammen -- die einzigen
        beiden bekannten Fehlerbilder. Validiert jede geaenderte Datei danach
        erneut; eine Datei, die auch nach dem Fix nicht sauber ist, wird als
        Fehler gemeldet statt still "repariert".
    ... --repo <pfad>
        Andere Wurzel als dieses Skript pruefen (z. B. der OneDrive-Mirror).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS_ROOT_NAME = "skills"

# Vorlagen-Assets wie skill-explorer/assets/skill-finder-template.md heissen
# zufaellig "skill*.md" (Windows-Dateisystem ist case-insensitiv, ein reines
# Glob wuerde sie mittreffen) und enthalten bewusst {{platzhalter}} statt
# echter Werte -- kein zu ladendes Skill-Frontmatter.
SKILL_FILE = re.compile(r"^SKILL(\.[a-z]{2})?\.md$")
IGNORIERTE_TEILE = {"_archive", "__pycache__"}

REQUIRED_FIELDS = ("name", "description")
BLOCK_SCALAR_VALUES = (">", "|", ">-", "|-", ">+", "|+")
TOP_LEVEL_STANDARD_FIELDS = frozenset({"name", "description", "license", "compatibility", "allowed-tools"})

# Hinweis, kein Fehler (2026-11-06): Ausgewaehlt wird ein Skill nur ueber `description`; der Rumpf ist fuer
# die Auswahl unsichtbar. Beschreibungen, die nur sagen WAS ein Skill ist, wurden in `claude plugin eval` nie
# aufgerufen (decide 0/3 -> 3/3, bugfix-protocol 2/6 -> 4/4 nach Umformulierung, skills#92). Grobe
# Stichwortsuche nach einem WANN-Satz in Englisch/Deutsch; geprueft wird je Skill die englische Fassung,
# sonst die Hauptfassung. Regel: docs/CONVENTIONS.md, Abschnitt "Beschreibung = Ausloeser".
# ponytail: Stichwortliste statt Sprachverstaendnis; uebersieht kreative Formulierungen, genuegt als Erinnerung.
AUSLOESER = re.compile(
    r"\b(use (when|for|this|whenever|it|to)|when the user|when you|trigger|invoke|"
    r"verwenden|verwende|nutzen|nutze|einsetzen|aktiviert sich|immer wenn|wenn der nutzer)\b"
    r"|(?:^|\s)/[a-z][\w-]+",
    re.IGNORECASE,
)


def skills_ohne_ausloeser(repo: Path) -> list[str]:
    """Skill-Ordner (relativ, mit /), deren description keinen erkennbaren Ausloeser nennt."""
    ohne = []
    for md in gefundene_skill_dateien(repo):
        if md.name != "SKILL.md":
            continue
        quelle = md.with_name("SKILL.en.md") if md.with_name("SKILL.en.md").exists() else md
        split = split_frontmatter(quelle.read_text(encoding="utf-8", errors="replace"))
        beschreibung = extract_scalar(split[0], "description") if split else None
        if beschreibung and not AUSLOESER.search(beschreibung):
            ohne.append(str(md.parent.relative_to(repo)).replace("\\", "/"))
    return sorted(ohne)

# Hinweis, kein Fehler (2026-11-15, T-20261115-110755565): Die Skill-Liste kuerzt jeden Eintrag (hier 300 Zeichen
# eingestellt, Standard 1536) und laesst bei Ueberlauf ganze Beschreibungen weg, zuerst die der am seltensten
# aufgerufenen Skills. Ein Ausloeser, der erst hinter dem Fenster steht, erreicht das Modell dann nicht. Quelle:
# code.claude.com/docs/en/skills (Abschnitt "Skill descriptions are cut short"). Regel: docs/CONVENTIONS.md.
AUSLOESER_FENSTER = 250


def skills_ausloeser_zu_spaet(repo: Path, fenster: int = AUSLOESER_FENSTER) -> list[str]:
    """Skill-Ordner, deren description einen Ausloeser nennt, aber erst NACH den ersten `fenster` Zeichen.

    Skills ganz ohne Ausloeser meldet `skills_ohne_ausloeser`; hier stehen nur die uebrigen mit zu spaetem WANN.
    """
    zu_spaet = []
    for md in gefundene_skill_dateien(repo):
        if md.name != "SKILL.md":
            continue
        quelle = md.with_name("SKILL.en.md") if md.with_name("SKILL.en.md").exists() else md
        split = split_frontmatter(quelle.read_text(encoding="utf-8", errors="replace"))
        beschreibung = extract_scalar(split[0], "description") if split else None
        if not beschreibung or not AUSLOESER.search(beschreibung):
            continue
        if not AUSLOESER.search(beschreibung[:fenster]):
            zu_spaet.append(str(md.parent.relative_to(repo)).replace("\\", "/"))
    return sorted(zu_spaet)


TOP_KEY = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*):(.*)$")
DESC_LINE = re.compile(r"^description:(.*)$")
BLOCK_SCALAR_HEAD = re.compile(r"^description:\s*[>|][+-]?\s*$")
NEXT_KEY = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*:")


def gefundene_skill_dateien(repo: Path) -> list[Path]:
    skills_root = repo / SKILLS_ROOT_NAME
    if not skills_root.is_dir():
        return []
    return sorted(
        p for p in skills_root.rglob("*.md")
        if SKILL_FILE.match(p.name)
        and not (set(p.relative_to(repo).parts) & IGNORIERTE_TEILE)
    )


def split_frontmatter(text: str) -> tuple[str, str] | None:
    """Gibt (frontmatter, rest) zurueck, oder None wenn keins vorliegt."""
    if not text.startswith("---"):
        return None
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None
    return parts[1], parts[2]


def _frontmatter_findings(fm: str) -> list[str]:
    """Stdlib-only Strukturpruefung fuer die zwei bekannten Bruchmuster.

    Lauft zeilenweise ueber die Frontmatter-Rohtexte. Jede nicht eingerueckte,
    nicht-leere Zeile muss `schluessel: wert` sein; alles direkt darauf
    folgende Eingerueckte/Leere gilt als Koerper dieses Schluessels (Faltblock
    ODER verschachteltes Mapping -- Letzteres wird hier nicht tiefer geprueft,
    das ist nicht der bekannte Fehlerfall). Zwei gezielte Zusatzchecks:
    ein `>`/`|`-Header, dessen naechste Nichtleer-Zeile NICHT eingerueckt ist
    (Bruchmuster 2), und ein blanker Ein-Zeilen-Wert mit einem ": " darin
    (Bruchmuster 1 -- genau das, was YAML als neue Mapping-Zeile lesen wuerde).
    """
    lines = fm.splitlines()
    n = len(lines)
    findings: list[str] = []
    i = 0
    saw_any_key = False
    while i < n:
        line = lines[i]
        stripped_line = line.strip()
        if not stripped_line or stripped_line.startswith("#"):
            i += 1  # leer oder ein voller YAML-Kommentar (z.B. Abschnittsueberschrift)
            continue
        if line[0] in " \t":
            findings.append(
                f"Zeile {i + 1}: eingerueckte Zeile ohne vorausgehenden "
                f"Schluessel: {line.strip()[:60]!r}"
            )
            i += 1
            continue
        m = TOP_KEY.match(line)
        if not m:
            findings.append(f"Zeile {i + 1}: keine gueltige 'schluessel: wert'-Zeile: {line[:60]!r}")
            i += 1
            continue
        saw_any_key = True
        key, value = m.group(1), m.group(2).strip()

        scan = i + 1
        while scan < n and lines[scan].strip() == "":
            scan += 1
        if value in BLOCK_SCALAR_VALUES and scan < n and lines[scan][0] not in " \t":
            findings.append(
                f"Zeile {scan + 1}: Faltblock von '{key}:' (Zeile {i + 1}) verlor "
                "die Einrueckung -- wird als eigene Mapping-Zeile gelesen"
            )
            i = scan
            continue

        if value and value not in BLOCK_SCALAR_VALUES and not value.startswith(('"', "'", "[", "{")):
            if ": " in value or value.endswith(":"):
                findings.append(
                    f"Zeile {i + 1}: unquotierter Wert von '{key}:' enthaelt ': ' "
                    f"-- wird als neue Mapping-Zeile gelesen: {value[:60]!r}"
                )

        j = i + 1
        while j < n and (lines[j].strip() == "" or lines[j][0] in " \t"):
            j += 1
        i = j

    if not saw_any_key:
        findings.append("keine einzige gueltige 'schluessel: wert'-Zeile gefunden")
    return findings


def _top_level_field_presence(fm: str) -> dict[str, bool]:
    """Schluessel -> traegt er einen nicht-leeren Wert (Einzeiler oder Koerper)?"""
    lines = fm.splitlines()
    n = len(lines)
    presence: dict[str, bool] = {}
    i = 0
    while i < n:
        line = lines[i]
        if not line.strip() or line[0] in " \t":
            i += 1
            continue
        m = TOP_KEY.match(line)
        if not m:
            i += 1
            continue
        key, value = m.group(1), m.group(2).strip()
        has_content = bool(value) and value not in BLOCK_SCALAR_VALUES
        j = i + 1
        while j < n and (lines[j].strip() == "" or lines[j][0] in " \t"):
            if lines[j].strip():
                has_content = True
            j += 1
        presence[key] = has_content
        i = j
    return presence


def _extract_block_scalar(lines: list[str], key: str, base_indent: int = 0) -> str | None:
    """Extract one scalar from lines at `base_indent`, supporting block/quoted/bare scalars."""
    n = len(lines)
    i = 0
    while i < n:
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        indent = len(line) - len(line.lstrip(" "))
        if indent != base_indent:
            i += 1
            continue
        m = TOP_KEY.match(line.lstrip(" "))
        if not m or m.group(1) != key:
            i += 1
            continue
        value = m.group(2).strip()
        if value in BLOCK_SCALAR_VALUES:
            body: list[str] = []
            j = i + 1
            while j < n and (not lines[j].strip() or (len(lines[j]) - len(lines[j].lstrip(" "))) > base_indent):
                if lines[j].strip():
                    body.append(lines[j].strip())
                j += 1
            return " ".join(body)
        if value.startswith('"'):
            try:
                return json.loads(value)
            except json.JSONDecodeError:
                return value[1:-1] if value.endswith('"') else value
        if len(value) >= 2 and value[0] == "'" and value[-1] == "'":
            return value[1:-1].replace("''", "'")
        return value
    return None


def _metadata_block_lines(lines: list[str]) -> tuple[list[str], int]:
    """Return indented lines belonging to the top-level `metadata:` block and its child indent."""
    for i, line in enumerate(lines):
        if not line.strip() or line[0] in " \t":
            continue
        m = TOP_KEY.match(line)
        if not m or m.group(1) != "metadata":
            continue
        if m.group(2).strip():
            return [], 2
        block: list[str] = []
        child_indent: int | None = None
        for sub in lines[i + 1 :]:
            if not sub.strip():
                block.append(sub)
                continue
            if sub[0] not in " \t":
                break
            if child_indent is None and not sub.lstrip().startswith("#"):
                child_indent = len(sub) - len(sub.lstrip(" "))
            block.append(sub)
        return block, (child_indent if child_indent is not None else 2)
    return [], 2


def extract_scalar(fm: str, key: str) -> str | None:
    """Decodes one scalar's resolved value, or None if absent.

    Standard top-level fields (`name`, `description`, `license`, `compatibility`,
    `allowed-tools`) check top-level first with `metadata:` fallback; all other
    fields check `metadata:` first with top-level fallback.
    """
    lines = fm.splitlines()
    meta_lines, meta_indent = _metadata_block_lines(lines)
    if key in TOP_LEVEL_STANDARD_FIELDS:
        top_val = _extract_block_scalar(lines, key, 0)
        if top_val is not None:
            return top_val
        return _extract_block_scalar(meta_lines, key, meta_indent) if meta_lines else None
    if meta_lines:
        meta_val = _extract_block_scalar(meta_lines, key, meta_indent)
        if meta_val is not None:
            return meta_val
    return _extract_block_scalar(lines, key, 0)


def pruefe(md: Path) -> list[str]:
    """Gibt alle Befunde zurueck; leere Liste = Datei ist in Ordnung."""
    text = md.read_text(encoding="utf-8", errors="replace")
    split = split_frontmatter(text)
    if split is None:
        return ["keine Frontmatter-Markierung '---' am Dateianfang bzw. "
                "Frontmatter-Block nicht mit zweitem '---' geschlossen"]
    fm, _ = split

    struktur_befunde = _frontmatter_findings(fm)
    if struktur_befunde:
        return struktur_befunde

    presence = _top_level_field_presence(fm)
    has_meta_language = bool(extract_scalar(fm, "language"))

    # Uebersetzungs-/Marker-Stubs (z.B. skills/assist/dev/SKILL.fr.md: nur
    # `language: fr`, Inhalt bleibt die englische Primaerfassung mit
    # Sprachbanner) tragen bewusst KEIN eigenes `name` -- sie erben es von der
    # Primaerfassung, wie `inherits_visibility()` in skill_tester.py es fuer
    # `visibility` bereits vormacht. 73 solcher Dateien wurden beim Entwurf
    # dieses Gates gemessen; kein einziger echter Primaer-Skill hat `language`
    # ohne `name`. Pflichtfelder gelten deshalb nur, wenn die Datei ueberhaupt
    # einen eigenen `name`-Schluessel deklariert.
    if "name" not in presence and ("language" in presence or has_meta_language):
        return []

    befunde = []
    for feld in REQUIRED_FIELDS:
        if not presence.get(feld):
            befunde.append(f"Pflichtfeld fehlt oder ist leer: {feld}")
    return befunde


def _fix_unquoted_description(fm: str) -> str | None:
    """Fehlerbild 1: einzeilige description mit problematischem Wert quoten."""
    lines = fm.splitlines(keepends=True)
    for i, line in enumerate(lines):
        stripped = line.rstrip("\r\n")
        eol = line[len(stripped):]
        m = DESC_LINE.match(stripped)
        if not m:
            continue
        raw_value = m.group(1)
        if raw_value.startswith(" "):
            raw_value = raw_value[1:]
        value = raw_value.strip()
        if value.startswith(('"', "'", ">", "|")):
            return None  # schon quotiert oder ein Block-Skalar
        lines[i] = "description: " + json.dumps(value, ensure_ascii=False) + eol
        return "".join(lines)
    return None


def _fix_broken_block_scalar(fm: str) -> str | None:
    """Fehlerbild 2: description: > -Block mit verlorener Einrueckung."""
    lines = fm.splitlines()
    desc_i = None
    for i, line in enumerate(lines):
        if BLOCK_SCALAR_HEAD.match(line):
            desc_i = i
            break
    if desc_i is None:
        return None

    j = desc_i + 1
    block_lines = []
    while j < len(lines) and not NEXT_KEY.match(lines[j]):
        block_lines.append(lines[j].strip())
        j += 1
    value = " ".join(zeile for zeile in block_lines if zeile)

    new_lines = (
        lines[:desc_i]
        + ["description: " + json.dumps(value, ensure_ascii=False)]
        + lines[j:]
    )
    return "\n".join(new_lines) + ("\n" if fm.endswith("\n") else "")


def fixe(md: Path) -> str | None:
    """Versucht die zwei bekannten Fehlerbilder mechanisch zu reparieren.

    Gibt eine kurze Statuszeile zurueck wenn etwas geaendert wurde, sonst
    None. Aendert nie den Wortlaut -- nur Quotierung/Zeilenfaltung.
    """
    text = md.read_text(encoding="utf-8", errors="replace")
    split = split_frontmatter(text)
    if split is None:
        return None
    fm, body = split

    if not _frontmatter_findings(fm):
        return None  # schon sauber, nichts zu tun

    neu = _fix_unquoted_description(fm) or _fix_broken_block_scalar(fm)
    if neu is None:
        return None

    reststoerungen = _frontmatter_findings(neu)
    if reststoerungen:
        return f"FIX FEHLGESCHLAGEN (unveraendert gelassen): {reststoerungen[0]}"

    md.write_text("---" + neu + "---" + body, encoding="utf-8")
    return "requotiert"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                      formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--repo", type=Path, default=REPO,
                         help="Repository-Wurzel (Standard: Wurzel dieses Skripts).")
    parser.add_argument("--fix", action="store_true",
                         help="Mechanisch requotieren, dann neu validieren.")
    args = parser.parse_args(argv)
    repo = args.repo.resolve()

    dateien = gefundene_skill_dateien(repo)
    if args.fix:
        fixe_anzahl = 0
        fix_fehlschlaege = []
        for md in dateien:
            ergebnis = fixe(md)
            if ergebnis is None:
                continue
            if ergebnis.startswith("FIX FEHLGESCHLAGEN"):
                fix_fehlschlaege.append((md, ergebnis))
            else:
                fixe_anzahl += 1
        if fixe_anzahl:
            print(f"{fixe_anzahl} Datei(en) requotiert.")
        if fix_fehlschlaege:
            print(f"{len(fix_fehlschlaege)} Datei(en) konnten NICHT automatisch "
                  "repariert werden:")
            for md, ergebnis in fix_fehlschlaege:
                print(f"  {md.relative_to(repo)}: {ergebnis}")

    befunde = []
    for md in dateien:
        for fehler in pruefe(md):
            befunde.append((str(md.relative_to(repo)).replace("\\", "/"), fehler))

    ohne_ausloeser = skills_ohne_ausloeser(repo)
    if ohne_ausloeser:
        print(f"Hinweis (blockiert nicht): {len(ohne_ausloeser)} Skill(s) ohne erkennbaren Ausloeser in "
              "`description` -- docs/CONVENTIONS.md, Abschnitt \"Beschreibung = Ausloeser\":")
        for pfad in ohne_ausloeser[:10]:
            print(f"  {pfad}")
        if len(ohne_ausloeser) > 10:
            print(f"  ... und {len(ohne_ausloeser) - 10} weitere")
        print()

    zu_spaet = skills_ausloeser_zu_spaet(repo)
    if zu_spaet:
        print(f"Hinweis (blockiert nicht): {len(zu_spaet)} Skill(s), deren Ausloeser erst nach den ersten "
              f"{AUSLOESER_FENSTER} Zeichen der `description` steht -- docs/CONVENTIONS.md, Abschnitt "
              "\"Beschreibung = Ausloeser\":")
        for pfad in zu_spaet[:10]:
            print(f"  {pfad}")
        if len(zu_spaet) > 10:
            print(f"  ... und {len(zu_spaet) - 10} weitere")
        print()

    if befunde:
        print(f"FEHLER: {len(befunde)} Befund(e) in SKILL*.md-Frontmatter "
              f"({len(dateien)} Dateien geprueft)\n")
        for pfad, fehler in befunde:
            print(f"  {pfad}: {fehler}")
        if not args.fix:
            print("\nMit --fix koennen bekannte Quotierungsfehler mechanisch "
                  "behoben werden.")
        return 1

    print(f"Skill-Frontmatter-Gate bestanden: {len(dateien)} SKILL*.md-Dateien geprueft.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
