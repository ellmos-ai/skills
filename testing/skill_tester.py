#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
skill_tester.py -- Skill-Qualitaetstester fuer die .SKILLS Bibliothek

Dreiperspektivisches Testverfahren:
  S-Tests (Statisch):         Automatisierte Frontmatter/Code-Pruefung
  L-Tests (LLM-Selbsterfahrung): Prompt-generierte LLM-Bewertung
  U-Tests (User-Erfahrung):  Interaktive Nutzerbewertung

Usage:
    python skill_tester.py test <skill-pfad>                   # STANDARD-Profil
    python skill_tester.py test <skill-pfad> --profile QUICK   # Schnelltest
    python skill_tester.py test <skill-pfad> --type static     # Nur S-Tests
    python skill_tester.py test <skill-pfad> --type llm        # Nur L-Tests generieren
    python skill_tester.py test <skill-pfad> --type user       # Nur U-Tests
    python skill_tester.py report <skill-name>                 # Letztes Ergebnis
    python skill_tester.py batch [--profile QUICK]             # Alle lokalen Skills testen
    python skill_tester.py batch --type static --ci [SKILL.md ...]
                                                               # CI/pre-commit Gate

Version: 1.0.0
"""

import ast
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path, PurePosixPath

sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = Path(__file__).parent
SKILLS_ROOT = SCRIPT_DIR.parent / "skills"
RESULTS_DIR = SCRIPT_DIR / "results"
PROFILES_DIR = SCRIPT_DIR / "profiles"


# ---------------------------------------------------------------------------
# Frontmatter Parser
# ---------------------------------------------------------------------------

TOP_LEVEL_STANDARD_FIELDS = frozenset(
    {"name", "description", "license", "compatibility", "allowed-tools"}
)


def _parse_yaml_scalar(val: str):
    """Parse a single-line YAML scalar or inline list."""
    val = val.strip()
    if val.lower() == 'true':
        return True
    if val.lower() == 'false':
        return False
    if val.lower() in ('null', '~'):
        return None
    if val.startswith('[') and val.endswith(']'):
        return [
            x.strip().strip('"').strip("'")
            for x in val[1:-1].split(',')
            if x.strip()
        ]
    return val.strip('"').strip("'")


def parse_frontmatter(text):
    """Extrahiert YAML-Frontmatter aus Markdown (inkl. mehrstufiger Bloecke wie metadata:)."""
    match = re.match(r'^---\s*\n(.*?)\n---', text, re.DOTALL)
    if not match:
        return {}

    lines = match.group(1).split('\n')

    def parse_block(start_idx: int, min_indent: int):
        mapping: dict = {}
        items: list | None = None
        i = start_idx
        n = len(lines)
        while i < n:
            raw = lines[i]
            stripped = raw.strip()
            if not stripped or stripped.startswith('#'):
                i += 1
                continue
            indent = len(raw) - len(raw.lstrip(' '))
            if indent < min_indent:
                break
            if stripped.startswith('- '):
                if items is None:
                    items = []
                items.append(_parse_yaml_scalar(stripped[2:]))
                i += 1
                continue
            m = re.match(r'^(\w[\w-]*)\s*:\s*(.*)$', stripped)
            if not m:
                i += 1
                continue
            key, val = m.group(1), m.group(2).strip()
            if val in ('>', '>-', '>', '|', '|-', '>+', '|+'):
                buf = []
                i += 1
                while i < n:
                    nxt = lines[i]
                    if not nxt.strip():
                        i += 1
                        continue
                    nxt_indent = len(nxt) - len(nxt.lstrip(' '))
                    if nxt_indent <= indent:
                        break
                    buf.append(nxt.strip())
                    i += 1
                mapping[key] = ' '.join(buf)
                continue
            if val == '':
                sub_val, i = parse_block(i + 1, indent + 1)
                mapping[key] = sub_val
                continue
            mapping[key] = _parse_yaml_scalar(val)
            i += 1
        return (items if items is not None and not mapping else mapping), i

    parsed, _ = parse_block(0, 0)
    return parsed if isinstance(parsed, dict) else {}


def resolve_frontmatter_fields(fm: dict) -> dict:
    """Resolve `metadata:` fields with legacy top-level fallback.

    Standard top-level fields (`name`, `description`, `license`, `compatibility`,
    `allowed-tools`) prefer top-level over `metadata:`; all other fields prefer
    `metadata:` over top-level.
    """
    if not isinstance(fm, dict):
        return {}
    resolved = dict(fm)
    meta = fm.get('metadata')
    if not isinstance(meta, dict):
        return resolved
    for key, val in meta.items():
        if val in (None, ''):
            continue
        if key in TOP_LEVEL_STANDARD_FIELDS:
            if resolved.get(key) in (None, ''):
                resolved[key] = val
        else:
            resolved[key] = val
    return resolved


FRONTMATTER_REQUIRED_FIELDS = (
    'name', 'version', 'type', 'author', 'created', 'updated', 'description',
    'standalone',
    # Pflicht seit 2026-08-23: Jeder Skill deklariert selbst, ob er nach aussen
    # darf. Ohne Feld gilt er als PRIVAT (fail-closed, siehe DEFAULT_VISIBILITY
    # in build_public_registry.py) -- ein vergessenes Feld verschweigt also nichts,
    # es haelt zurueck. Die Deklaration muss zum .gitignore-Zustand passen;
    # testing/privacy_gate.py blockiert Abweichungen in beide Richtungen.
    'visibility',
)


#: Minimal contract for the third-party areal. The nine house fields
#: (standalone, bach_compatible, provenance, visibility ...) are *our* convention,
#: not an external standard -- no foreign skill carries them. Demanding them would
#: force us to edit foreign frontmatter, which inflates every diff against
#: upstream, breaks resync, and turns "vendored unmodified" into a fiction. So the
#: areal has its own, smaller contract; sitting in it implies public visibility.
AREAL_REQUIRED_FIELDS = ('name', 'description', 'third_party', 'license', 'upstream')

#: SPDX identifiers accepted for the ``license`` field. Not a permission check --
#: that lives in testing/privacy_gate.py -- but a *form* check. Without one, the
#: field drifts into "MIT", "mit", "MIT License", "Apache 2.0" and "siehe LICENSE"
#: within months. The precedent is provenance.origin, which reached seven spellings
#: including free text because nobody ever checked its shape.
SPDX_PATTERN = re.compile(r'^[A-Za-z0-9.+-]+(?:\s+(?:AND|OR|WITH)\s+[A-Za-z0-9.+-]+)*$')


def in_third_party_areal(skill_path):
    """True when the skill lives in the areal for redistributed foreign material."""
    parts = Path(skill_path).resolve().parts
    return len(parts) >= 2 and parts[-2] == 'third-party'


def inherits_visibility(skill_path):
    """True fuer Sprachvarianten -- sie erben die Sichtbarkeit des Elternskills.

    Ein Skill ist ein *Ordner*, keine Datei: `skills/dev/bugsweep/` enthaelt die
    kanonische SKILL.md und daneben EN/, ES/, JA/, RU/, ZH/ mit Uebersetzungen.
    Sichtbarkeit gilt fuer den ganzen Ordner -- .gitignore und die Registry
    arbeiten ohnehin auf Ordnerebene. Das Feld in jeder Uebersetzung zu
    wiederholen, waere nicht nur Redundanz, sondern eine zweite Wahrheit, die
    von der ersten abweichen kann: eine deutsche Fassung auf `private-only` zu
    setzen und die englische auf `public` zu vergessen, waere genau der stille
    Widerspruch, den dieses Feld verhindern soll.
    """
    parent = Path(skill_path).resolve().parent
    return (parent / "SKILL.md").is_file()


def frontmatter_gate_errors(skill_path):
    """Return blocking frontmatter errors for CI and pre-commit."""
    skill_md = Path(skill_path) / "SKILL.md"
    if not skill_md.exists():
        return ["SKILL.md nicht gefunden"]

    text = skill_md.read_text(encoding='utf-8', errors='replace')
    fm = resolve_frontmatter_fields(parse_frontmatter(text))
    if not fm:
        return ["YAML-Frontmatter fehlt oder ist nicht lesbar"]

    errors = []
    inherits = inherits_visibility(skill_path)
    areal = in_third_party_areal(skill_path)
    required = AREAL_REQUIRED_FIELDS if areal else FRONTMATTER_REQUIRED_FIELDS
    for field in required:
        if field == 'visibility' and inherits:
            continue
        if field not in fm or fm[field] in (None, ''):
            errors.append(f"Pflichtfeld fehlt: {field}")

    licence = fm.get('license')
    if licence not in (None, '') and not SPDX_PATTERN.fullmatch(str(licence).strip()):
        errors.append(
            f"license '{licence}' ist keine SPDX-Kennung (z. B. MIT, Apache-2.0, "
            "GPL-3.0-or-later); siehe docs/CONVENTIONS.md"
        )

    name = str(fm.get('name', ''))
    if name and not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name):
        errors.append(f"Name ist nicht kebab-case: {name}")

    version = str(fm.get('version', ''))
    if version and not re.fullmatch(r'\d+\.\d+\.\d+', version):
        errors.append(f"Version ist nicht SemVer: {version}")

    if 'standalone' in fm and not isinstance(fm['standalone'], bool):
        errors.append("standalone muss true oder false sein")

    # T-20260818-730952791: Vier Skills wurden am 2026-08-17 in einen Kategorie-
    # Ordner kopiert, der ihrem eigenen `category:`-Feld widersprach (z.B.
    # category: dev, physisch aber unter utilities/). Genau dieser Widerspruch
    # war in allen vier Faellen das eindeutige, billig pruefbare Erkennungsmerkmal
    # -- category ist laut docs/CONVENTIONS.md "Themen-Kategorie (Ordnername)",
    # also per Konvention identisch zum Elternordner. `_`-Ordner (_archive,
    # _templates, _examples) sind bewusst ausgenommen: dort gilt die Konvention
    # nicht (Archiv-/Vorlagen-Inhalte behalten ihr urspruengliches category-Feld).
    category = fm.get('category')
    if category and not areal:
        # Im third-party-Areal gilt die Konvention bewusst nicht: Der Ordner sagt
        # dort, WOHER der Skill kommt, nicht WORUM es geht. Ein fremder Videoskill
        # bleibt inhaltlich 'utilities', auch wenn er unter third-party/ liegt --
        # die Kategorie zu ueberschreiben wuerde Information vernichten.
        # Uebersetzungs-Unterordner (z.B. skills/utilities/think/en/SKILL.md,
        # `skill_path` = ".../think/en") schieben den erwarteten Themen-Ordner
        # eine Ebene tiefer ein: der Vergleich muss weiterhin gegen
        # "utilities" (den Elternordner des SKILL-Ordners "think/") laufen,
        # nicht gegen dessen eigenen Sprachordner "en/". `inherits` erkennt
        # genau diesen Fall bereits (Geschwister-SKILL.md eine Ebene hoeher).
        skill_dir = Path(skill_path).resolve()
        category_folder = (skill_dir.parent if inherits else skill_dir).parent.name
        if not category_folder.startswith('_') and str(category).strip() != category_folder:
            errors.append(
                f"category '{category}' widerspricht dem Ordner '{category_folder}/' "
                "(Konvention: category muss dem Ordnernamen entsprechen, siehe "
                "docs/CONVENTIONS.md)"
            )

    return errors


# ---------------------------------------------------------------------------
# S-Tests (Statisch / Automatisiert)
# ---------------------------------------------------------------------------

def s001_frontmatter(skill_path):
    """S001: Frontmatter-Pflichtfelder und Typen pruefen."""
    skill_md = skill_path / "SKILL.md"
    if not skill_md.exists():
        return 0, "SKILL.md nicht gefunden"

    text = skill_md.read_text(encoding='utf-8', errors='replace')
    fm = resolve_frontmatter_fields(parse_frontmatter(text))

    base_fields = (AREAL_REQUIRED_FIELDS if in_third_party_areal(skill_path)
                   else FRONTMATTER_REQUIRED_FIELDS)
    required = [
        field for field in base_fields
        if not (field == 'visibility' and inherits_visibility(skill_path))
    ]
    recommended = ['anthropic_compatible', 'category', 'tags',
                   'language', 'status', 'dependencies']

    missing_req = [f for f in required if f not in fm]
    missing_rec = [f for f in recommended if f not in fm]
    has_provenance = isinstance(fm.get('provenance'), dict)

    score = 5.0
    details = []

    if missing_req:
        score -= len(missing_req) * 1.0
        details.append(f"Pflichtfelder fehlen: {missing_req}")

    if missing_rec:
        penalty = len(missing_rec) * 0.2
        score -= min(penalty, 1.5)
        details.append(f"Empfohlene Felder fehlen: {missing_rec}")

    if not has_provenance and fm.get('bach_origin'):
        score -= 0.5
        details.append("bach_origin=true aber kein provenance-Block")

    # Version format check
    version = fm.get('version', '')
    if version and not re.match(r'^\d+\.\d+\.\d+$', str(version)):
        score -= 0.5
        details.append(f"Version '{version}' nicht im SemVer-Format")

    score = max(0, min(5, score))
    return round(score, 1), "; ".join(details) if details else "Alle Felder korrekt"


def s002_completeness(skill_path):
    """S002: Inhaltliche Vollstaendigkeit pruefen."""
    skill_md = skill_path / "SKILL.md"
    if not skill_md.exists():
        return 0, "SKILL.md nicht gefunden"

    text = skill_md.read_text(encoding='utf-8', errors='replace')
    body = re.sub(r'^---\s*\n.*?\n---\s*\n', '', text, count=1, flags=re.DOTALL)

    checks = {
        'title': bool(re.search(r'^#\s+\S', body, re.MULTILINE)),
        'description_text': len(body.strip()) > 200,
        'changelog': 'changelog' in body.lower(),
        'example': bool(re.search(r'```|Beispiel|Example|Nutzung|Usage', body, re.IGNORECASE)),
        'sections': body.count('\n## ') >= 2,
    }

    # Third-party areal: the skill reproduces foreign upstream material as-is
    # (docs/CONVENTIONS.md, skills/third-party/README.md) -- house structural
    # conventions like changelog/title/sections are deliberately not imposed
    # on it. Only the substance check (real content present) still applies.
    if in_third_party_areal(skill_path):
        for key in ('title', 'changelog', 'example', 'sections'):
            checks.pop(key, None)

    # Therapy skills: ethics reference
    fm = resolve_frontmatter_fields(parse_frontmatter(text))
    if fm.get('category') == 'therapy':
        checks['ethics_ref'] = 'ETHICS.md' in body

    passed = sum(1 for v in checks.values() if v)
    total = len(checks)
    score = (passed / total) * 5

    missing = [k for k, v in checks.items() if not v]
    detail = f"{passed}/{total} Kriterien erfuellt"
    if missing:
        detail += f" (fehlt: {missing})"

    return round(score, 1), detail


def s003_dependencies(skill_path):
    """S003: Abhaengigkeiten analysieren."""
    skill_md = skill_path / "SKILL.md"
    if not skill_md.exists():
        return 0, "SKILL.md nicht gefunden"

    fm = resolve_frontmatter_fields(parse_frontmatter(skill_md.read_text(encoding='utf-8', errors='replace')))
    deps = fm.get('dependencies', {})

    py_files = list(skill_path.rglob("*.py"))
    has_code = len(py_files) > 0

    score = 5.0
    details = []

    if isinstance(deps, dict):
        pip_deps = deps.get('python', [])
        service_deps = deps.get('services', [])

        if pip_deps:
            score -= len(pip_deps) * 0.3
            details.append(f"pip: {pip_deps}")
        if service_deps:
            score -= len(service_deps) * 0.5
            details.append(f"services: {service_deps}")
        if not pip_deps and not service_deps:
            details.append("Zero Dependencies")
    else:
        if has_code:
            score -= 0.5
            details.append("dependencies-Block fehlt trotz Python-Code")

    # Check if py files import non-stdlib
    external_imports = set()
    stdlib_plus = {
        'os', 'sys', 're', 'json', 'pathlib', 'datetime', 'typing',
        'collections', 'functools', 'itertools', 'math', 'hashlib',
        'uuid', 'copy', 'io', 'abc', 'dataclasses', 'enum', 'textwrap',
        'argparse', 'unittest', 'sqlite3', 'csv', 'xml', 'html',
        'http', 'urllib', 'email', 'logging', 'subprocess', 'shutil',
        'tempfile', 'glob', 'fnmatch', 'stat', 'time', 'calendar',
        'random', 'string', 'struct', 'codecs', 'base64', 'binascii',
        'platform', 'socket', 'contextlib', 'warnings', 'traceback',
        'inspect', 'importlib', 'pkgutil', 'pprint', 'difflib',
        'configparser', 'threading', 'multiprocessing', 'concurrent',
        'asyncio', 'signal', 'getpass', 'secrets', 'wave', '__future__',
        'ast', 'queue', 'zipfile', 'tarfile', 'gzip', 'pickle', 'array',
        'shlex',
    }

    for py_file in py_files:
        try:
            tree = ast.parse(py_file.read_text(encoding='utf-8', errors='replace'))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        top = alias.name.split('.')[0]
                        if top not in stdlib_plus:
                            external_imports.add(top)
                elif isinstance(node, ast.ImportFrom):
                    if node.module and node.level == 0:
                        top = node.module.split('.')[0]
                        if top not in stdlib_plus:
                            external_imports.add(top)
        except SyntaxError:
            score -= 0.5
            details.append(f"SyntaxError: {py_file.name}")

    # Check declared vs actual. Scripts within the same skill (e.g. a test
    # importing a sibling module via sys.path insertion) are not external
    # dependencies, regardless of what the sibling happens to be named.
    sibling_modules = {p.stem for p in py_files}
    declared = set(deps.get('python', [])) if isinstance(deps, dict) else set()
    undeclared = external_imports - declared - sibling_modules - {
        'scripts', 'generator', 'services', 'sources', 'workflows', 'policies',
        'prompt_templates', 'kontext', 'schemas', 'templates', 'examples',
    }
    if undeclared:
        score -= len(undeclared) * 0.3
        details.append(f"Nicht deklarierte Imports: {undeclared}")

    score = max(0, min(5, score))
    return round(score, 1), "; ".join(details) if details else "Keine Abhaengigkeiten"


def s004_code_quality(skill_path):
    """S004: Code-Qualitaet der Python-Scripts."""
    py_files = list(skill_path.rglob("*.py"))
    if not py_files:
        return 5.0, "Kein Python-Code (reiner Dokumentations-Skill)"

    score = 5.0
    details = []
    total_lines = 0
    total_docstrings = 0

    for py_file in py_files:
        if py_file.name == '__init__.py':
            continue
        try:
            content = py_file.read_text(encoding='utf-8', errors='replace')
            lines = content.split('\n')
            total_lines += len(lines)

            # Docstring check
            tree = ast.parse(content)
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef)):
                    if (node.body and isinstance(node.body[0], ast.Expr)
                            and isinstance(node.body[0].value, ast.Constant)
                            and isinstance(node.body[0].value.value, str)):
                        total_docstrings += 1

            # Hardcoded paths
            if re.search(r'C:\\Users\\|/home/\w+/', content):
                score -= 0.5
                details.append(f"{py_file.name}: Hardcodierte Pfade")

            # Print statt logging (minor)
            emoji_prints = len(re.findall(r'print\(.*[\U0001F300-\U0001F9FF]', content))
            if emoji_prints > 0:
                details.append(f"{py_file.name}: {emoji_prints}x Emoji in print()")

        except SyntaxError as e:
            score -= 1.0
            details.append(f"{py_file.name}: SyntaxError ({e})")

    if total_lines > 0 and total_lines > 50 and total_docstrings == 0:
        score -= 0.5
        details.append("Keine Docstrings in groesserem Code")

    score = max(0, min(5, score))
    return round(score, 1), "; ".join(details) if details else f"{len(py_files)} Dateien, Code sauber"


def s005_standalone_check(skill_path):
    """S005: Standalone-Faehigkeit pruefen (keine BACH/User-Abhaengigkeiten)."""
    score = 5.0
    details = []
    violations = []

    patterns = {
        'BACH CLI': r'bach\s+(psycho|task|skills|tools)\s',
        'BACH API': r'from\s+bach_api\s+import|import\s+bach_api',
        'BACH internal': r'from\s+(tools|core|hub)\.\w+\s+import',
        'BACH DB': r'bach\.db',
        'User path': (
            # Placeholder markers (<, %, $, an ellipsis, or a regex character
            # class like [a-z]) after Users\/home/ mean the text is teaching
            # about or scanning for the pattern, not leaking a real path.
            r'C:\\Users\\(?!user(?:name)?\\|<|%|\$|…|\[)[^\\\s]+'
            r'|/c/Users/(?!user(?:name)?/|<|\$|…|\[)[^/\s]+'
            r'|/home/(?!user(?:name)?/|<|\$|…|\[)[^/\s]+'
        ),
        'parent_agent': r'^parent_agent:',
        'expert field': r'^expert:\s+\w',
    }

    for filepath in skill_path.rglob("*"):
        if filepath.is_dir() or filepath.suffix not in ['.md', '.py', '.txt', '.json']:
            continue
        try:
            content = filepath.read_text(encoding='utf-8', errors='replace')
            for label, pattern in patterns.items():
                matches = re.findall(pattern, content, re.MULTILINE | re.IGNORECASE)
                if matches:
                    violations.append(f"{filepath.name}: {label} ({len(matches)}x)")
        except Exception:
            pass

    if violations:
        score -= len(violations) * 0.5
        details = violations
    else:
        details = ["Keine BACH/User-Abhaengigkeiten gefunden"]

    # Check frontmatter standalone flag
    skill_md = skill_path / "SKILL.md"
    if skill_md.exists():
        fm = resolve_frontmatter_fields(parse_frontmatter(skill_md.read_text(encoding='utf-8', errors='replace')))
        if fm.get('standalone') is False and not violations:
            details.append("standalone=false aber keine Abhaengigkeiten erkannt")
        elif fm.get('standalone') is True and violations:
            score -= 1.0
            details.append("WARNUNG: standalone=true aber Abhaengigkeiten vorhanden!")

    score = max(0, min(5, score))
    return round(score, 1), "; ".join(details)


S_TESTS = {
    'S001': ('Frontmatter', s001_frontmatter),
    'S002': ('Vollstaendigkeit', s002_completeness),
    'S003': ('Dependencies', s003_dependencies),
    'S004': ('Code-Qualitaet', s004_code_quality),
    'S005': ('Standalone-Check', s005_standalone_check),
}


# ---------------------------------------------------------------------------
# L-Tests (LLM-Selbsterfahrung) -- Prompt-Generator
# ---------------------------------------------------------------------------

def generate_l_test_prompt(skill_path):
    """Generiert den Prompt fuer LLM-Selbsterfahrungstests."""
    skill_md = skill_path / "SKILL.md"
    if not skill_md.exists():
        return None

    content = skill_md.read_text(encoding='utf-8', errors='replace')
    fm = parse_frontmatter(content)
    name = fm.get('name', skill_path.name)

    prompt = f"""# LLM-Selbsterfahrungstest: {name}

Du bist ein LLM-Tester. Du hast gerade den folgenden Skill geladen.
Bewerte ihn aus deiner eigenen Erfahrung als KI-Assistent.

---

## Der Skill

```markdown
{content}
```

---

## Deine Aufgabe

Bewerte den Skill anhand dieser 6 Kriterien (jeweils 0-5 Punkte).
Antworte AUSSCHLIESSLICH im folgenden JSON-Format:

```json
{{
  "L001_readability": {{
    "score": <0-5>,
    "notes": "Verstehe ich sofort, was der Skill tut? Ist die Struktur klar?"
  }},
  "L002_applicability": {{
    "score": <0-5>,
    "notes": "Kann ich den Skill sofort anwenden, ohne Zusatzwissen?"
  }},
  "L003_completeness": {{
    "score": <0-5>,
    "notes": "Fehlt mir etwas Wesentliches, um den Skill zu nutzen?"
  }},
  "L004_standalone": {{
    "score": <0-5>,
    "notes": "Brauche ich externes Wissen oder andere Systeme?"
  }},
  "L005_prompt_quality": {{
    "score": <0-5>,
    "notes": "Sind die Anweisungen klar, praezise und effektiv?"
  }},
  "L006_example_quality": {{
    "score": <0-5>,
    "notes": "Helfen die Beispiele beim Verstaendnis? Sind genug vorhanden?"
  }},
  "summary": {{
    "strengths": ["...", "..."],
    "weaknesses": ["...", "..."],
    "one_sentence": "Zusammenfassung in einem Satz"
  }}
}}
```

## Bewertungsskala

- 5 = Exzellent (Vorbildlich, nichts zu verbessern)
- 4 = Gut (Kleine Verbesserungen moeglich)
- 3 = Akzeptabel (Funktioniert, aber deutlicher Verbesserungsbedarf)
- 2 = Mangelhaft (Wesentliche Probleme)
- 1 = Schlecht (Kaum nutzbar)
- 0 = Unbrauchbar

## Wichtig

- Bewerte EHRLICH. Ein Score von 5 ist selten.
- Begruende jeden Score kurz.
- Wenn der Skill Code enthaelt: Pruefe ob du den Code verstehst und anwenden koenntest.
- Wenn der Skill ein Protokoll ist: Pruefe ob du die Schritte ausfuehren koenntest.
"""
    return prompt


# ---------------------------------------------------------------------------
# U-Tests (User-Erfahrung) -- Interaktiv
# ---------------------------------------------------------------------------

def run_u_tests_interactive(skill_path):
    """Fuehrt interaktive User-Erfahrungstests durch."""
    fm_text = (skill_path / "SKILL.md").read_text(encoding='utf-8', errors='replace')
    fm = resolve_frontmatter_fields(parse_frontmatter(fm_text))
    name = fm.get('name', skill_path.name)

    print(f"\n{'='*60}")
    print(f"  U-TEST: User-Erfahrung fuer '{name}'")
    print(f"{'='*60}")
    print("\nBitte bewerte den Skill nach deiner Nutzungserfahrung.")
    print("Skala: 0 (unbrauchbar) bis 5 (exzellent)\n")

    tests = {
        'U001': 'Aufgaben-Erfuellung: Hat der Skill gemacht, was du wolltest?',
        'U002': 'Ergebnis-Qualitaet: War das Ergebnis gut genug?',
        'U003': 'Effizienz: War der Weg zum Ergebnis effizient?',
        'U004': 'Ueberraschungen: Gab es unerwartetes Verhalten? (5=keine, 0=viele)',
        'U005': 'Wiederverwendbarkeit: Wuerdest du den Skill nochmal nutzen?',
    }

    results = {}
    for test_id, question in tests.items():
        while True:
            try:
                raw = input(f"  {test_id} - {question}\n  Score (0-5): ").strip()
                score = float(raw)
                if 0 <= score <= 5:
                    notes = input("  Anmerkung (optional, Enter=skip): ").strip()
                    results[test_id] = {
                        'score': score,
                        'notes': notes if notes else ''
                    }
                    print()
                    break
                else:
                    print("  Bitte 0-5 eingeben.")
            except ValueError:
                print("  Bitte eine Zahl eingeben.")
            except EOFError:
                return results

    # Optional: Welche Aufgabe wurde getestet?
    try:
        task = input("  Welche Aufgabe hast du dem Skill gegeben? (optional): ").strip()
        if task:
            results['_task_description'] = task
    except EOFError:
        pass

    return results


# ---------------------------------------------------------------------------
# Profil-Laden
# ---------------------------------------------------------------------------

PROFILES = {
    'QUICK': {
        's_tests': ['S001', 'S005'],
        'l_tests': ['L001', 'L002'],
        'u_tests': [],
    },
    'STANDARD': {
        's_tests': ['S001', 'S002', 'S003', 'S004', 'S005'],
        'l_tests': ['L001', 'L002', 'L003', 'L004', 'L005', 'L006'],
        'u_tests': [],
    },
    'FULL': {
        's_tests': ['S001', 'S002', 'S003', 'S004', 'S005'],
        'l_tests': ['L001', 'L002', 'L003', 'L004', 'L005', 'L006'],
        'u_tests': ['U001', 'U002', 'U003', 'U004', 'U005'],
    },
    'STATIC': {
        's_tests': ['S001', 'S002', 'S003', 'S004', 'S005'],
        'l_tests': [],
        'u_tests': [],
    },
    'LLM_ONLY': {
        's_tests': [],
        'l_tests': ['L001', 'L002', 'L003', 'L004', 'L005', 'L006'],
        'u_tests': [],
    },
    'USER_ONLY': {
        's_tests': [],
        'l_tests': [],
        'u_tests': ['U001', 'U002', 'U003', 'U004', 'U005'],
    },
}


# ---------------------------------------------------------------------------
# Score-Berechnung
# ---------------------------------------------------------------------------

def calculate_dimensions(s_results, l_results, u_results):
    """Berechnet die 5 Fitness-Dimensionen."""
    def avg(*keys_and_dicts):
        vals = []
        for key, d in keys_and_dicts:
            if key in d and isinstance(d[key], dict) and 'score' in d[key]:
                vals.append(d[key]['score'])
        return round(sum(vals) / len(vals), 1) if vals else None

    dims = {}
    dims['d1_clarity'] = avg(('L001', l_results), ('L005', l_results), ('U003', u_results))
    dims['d2_completeness'] = avg(('S002', s_results), ('L003', l_results), ('L006', l_results))
    dims['d3_independence'] = avg(('S003', s_results), ('S005', s_results), ('L004', l_results))
    dims['d4_effectiveness'] = avg(('U001', u_results), ('U002', u_results), ('U005', u_results))
    dims['d5_efficiency'] = avg(('S004', s_results), ('U003', u_results))

    return {k: v for k, v in dims.items() if v is not None}


def calculate_quality_score(s_results, l_results, u_results):
    """Berechnet den gewichteten Gesamtscore."""
    def avg_score(results):
        scores = [v['score'] for v in results.values()
                  if isinstance(v, dict) and 'score' in v]
        return sum(scores) / len(scores) if scores else None

    s_avg = avg_score(s_results)
    l_avg = avg_score(l_results)
    u_avg = avg_score(u_results)

    parts = []
    weights = []

    if s_avg is not None:
        parts.append(s_avg * 0.25)
        weights.append(0.25)
    if l_avg is not None:
        parts.append(l_avg * 0.50)
        weights.append(0.50)
    if u_avg is not None:
        parts.append(u_avg * 0.25)
        weights.append(0.25)

    if not weights:
        return 0.0

    # Normalize weights if not all test types present
    total_weight = sum(weights)
    return round(sum(parts) / total_weight, 2)


# ---------------------------------------------------------------------------
# Skill finden
# ---------------------------------------------------------------------------

def find_skill(identifier):
    """Findet Skill-Pfad anhand Name oder Pfad."""
    # Direkter Pfad (resolve: relative Pfade normalisieren, sonst crasht
    # spaeter skill_path.relative_to(SKILLS_ROOT) mit ValueError)
    p = Path(identifier)
    if p.exists() and (p / "SKILL.md").exists():
        return p.resolve()

    # Relative zum Skills-Root
    rel = SKILLS_ROOT / identifier
    if rel.exists() and (rel / "SKILL.md").exists():
        return rel

    # Suche nach Name
    for skill_dir in SKILLS_ROOT.rglob("SKILL.md"):
        if skill_dir.parent.name == identifier:
            return skill_dir.parent

    # Suche in Kategorien
    for cat_dir in SKILLS_ROOT.iterdir():
        if cat_dir.is_dir() and not cat_dir.name.startswith('_'):
            candidate = cat_dir / identifier
            if candidate.exists() and (candidate / "SKILL.md").exists():
                return candidate

    return None


def find_all_skills():
    """Findet alle Skills in der Bibliothek."""
    skills = []
    for skill_md in SKILLS_ROOT.rglob("SKILL.md"):
        if '_templates' not in str(skill_md) and '_examples' not in str(skill_md):
            skills.append(skill_md.parent)
    return sorted(skills, key=lambda p: p.name)


def find_tracked_skills():
    """Find public skills from Git's index instead of local ignored content."""
    repo_root = SKILLS_ROOT.parent
    completed = subprocess.run(
        ['git', 'ls-files', '--', 'skills/**/SKILL.md'],
        cwd=repo_root,
        check=True,
        capture_output=True,
        text=True,
        encoding='utf-8',
    )
    skills = []
    for relative_file in completed.stdout.splitlines():
        parts = PurePosixPath(relative_file).parts
        if len(parts) != 4:
            continue
        skill_dir = (repo_root / relative_file).resolve().parent
        if (skill_dir / 'SKILL.md').is_file():
            skills.append(skill_dir)
    return sorted(set(skills), key=lambda p: str(p).lower())


def resolve_batch_skills(identifiers=None, tracked_only=False):
    """Resolve pre-commit file arguments or the complete requested inventory."""
    if not identifiers:
        return find_tracked_skills() if tracked_only else find_all_skills()

    skills = []
    for identifier in identifiers:
        candidate = Path(identifier)
        if candidate.is_file() and candidate.name == 'SKILL.md':
            skill_path = candidate.resolve().parent
        else:
            skill_path = find_skill(identifier)
        if not skill_path:
            raise ValueError(f"Skill nicht gefunden: {identifier}")
        skill_path = Path(skill_path).resolve()

        # A changed file can be a language-subfolder copy
        # (skills/<category>/<name>/<lang>/SKILL.md) rather than the
        # canonical skill root (skills/<category>/<name>/SKILL.md, exactly
        # 2 parts below SKILLS_ROOT -- the same depth find_tracked_skills()
        # requires). Running full S-tests against the subfolder itself
        # would demand house fields (name/version/...) that a translation
        # copy is deliberately exempt from. Walk up to the real skill root
        # instead, same as the tracked-only full-repo scan already does.
        try:
            rel_parts = skill_path.relative_to(SKILLS_ROOT).parts
        except ValueError:
            rel_parts = ()
        if len(rel_parts) > 2:
            skill_path = SKILLS_ROOT.joinpath(*rel_parts[:2])

        skills.append(skill_path)

    return sorted(set(skills), key=lambda p: str(p).lower())


# ---------------------------------------------------------------------------
# Hauptbefehle
# ---------------------------------------------------------------------------

def cmd_test(skill_identifier, profile_name='STANDARD', test_type=None):
    """Fuehrt Tests fuer einen Skill durch."""
    skill_path = find_skill(skill_identifier)
    if not skill_path:
        print(f"Skill nicht gefunden: {skill_identifier}")
        return None

    fm_text = (skill_path / "SKILL.md").read_text(encoding='utf-8', errors='replace')
    fm = resolve_frontmatter_fields(parse_frontmatter(fm_text))
    name = fm.get('name', skill_path.name)

    profile = PROFILES.get(profile_name, PROFILES['STANDARD'])

    # Override profile by test_type
    if test_type == 'static':
        profile = PROFILES['STATIC']
    elif test_type == 'llm':
        profile = PROFILES['LLM_ONLY']
    elif test_type == 'user':
        profile = PROFILES['USER_ONLY']

    print(f"\n{'='*60}")
    print(f"  SKILL-TEST: {name}")
    try:
        rel_path = skill_path.resolve().relative_to(SKILLS_ROOT.resolve())
    except ValueError:
        rel_path = skill_path
    print(f"  Pfad: {rel_path}")
    print(f"  Profil: {profile_name}")
    print(f"  Datum: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print(f"{'='*60}\n")

    s_results = {}
    l_results = {}
    u_results = {}

    # --- S-Tests ---
    if profile['s_tests']:
        print("--- S-TESTS (Statisch) ---\n")
        for test_id in profile['s_tests']:
            if test_id in S_TESTS:
                label, func = S_TESTS[test_id]
                score, detail = func(skill_path)
                s_results[test_id] = {'score': score, 'details': detail}
                status = "OK" if score >= 3 else "!!"
                print(f"  [{status}] {test_id} {label}: {score}/5  ({detail})")
        print()

    # --- L-Tests ---
    if profile['l_tests']:
        print("--- L-TESTS (LLM-Selbsterfahrung) ---\n")
        prompt = generate_l_test_prompt(skill_path)
        if prompt:
            prompt_file = RESULTS_DIR / f"{name}_l_test_prompt.md"
            prompt_file.write_text(prompt, encoding='utf-8')
            print(f"  L-Test Prompt generiert: {prompt_file.name}")
            print("  Fuehre diesen Prompt in einer separaten Claude-Session aus.")
            print(f"  Speichere das JSON-Ergebnis als: results/{name}_l_results.json")
            print()

            # Try to load existing L-results
            l_file = RESULTS_DIR / f"{name}_l_results.json"
            if l_file.exists():
                try:
                    l_data = json.loads(l_file.read_text(encoding='utf-8'))
                    for key, val in l_data.items():
                        if key.startswith('L') and isinstance(val, dict):
                            l_results[key.split('_')[0]] = val
                    print(f"  Vorhandene L-Ergebnisse geladen ({len(l_results)} Tests)")
                except json.JSONDecodeError:
                    print("  L-Ergebnisse nicht parsebar")
        print()

    # --- U-Tests ---
    if profile['u_tests']:
        u_results = run_u_tests_interactive(skill_path)

    # --- Scores ---
    dimensions = calculate_dimensions(s_results, l_results, u_results)
    quality = calculate_quality_score(s_results, l_results, u_results)

    print(f"\n{'='*60}")
    print(f"  ERGEBNIS: {name}")
    print(f"{'='*60}")

    if s_results:
        s_avg = sum(v['score'] for v in s_results.values()) / len(s_results)
        print(f"  S-Tests (Statisch):     {s_avg:.1f}/5")
    if l_results:
        l_avg = sum(v['score'] for v in l_results.values() if 'score' in v) / max(1, len([v for v in l_results.values() if 'score' in v]))
        print(f"  L-Tests (LLM):          {l_avg:.1f}/5")
    if u_results:
        u_scores = [v['score'] for v in u_results.values() if isinstance(v, dict) and 'score' in v]
        if u_scores:
            print(f"  U-Tests (User):         {sum(u_scores)/len(u_scores):.1f}/5")

    if dimensions:
        print("\n  Dimensionen:")
        dim_labels = {
            'd1_clarity': 'Klarheit',
            'd2_completeness': 'Vollstaendigkeit',
            'd3_independence': 'Unabhaengigkeit',
            'd4_effectiveness': 'Wirksamkeit',
            'd5_efficiency': 'Effizienz',
        }
        for key, val in dimensions.items():
            print(f"    {dim_labels.get(key, key)}: {val}/5")

    rating = "Exzellent" if quality >= 4 else "Gut" if quality >= 3 else "Akzeptabel" if quality >= 2 else "Mangelhaft" if quality >= 1 else "Unbrauchbar"
    print(f"\n  QUALITY SCORE: {quality}/5  ({rating})")
    print(f"{'='*60}\n")

    # --- Ergebnis speichern ---
    result = {
        'meta': {
            'skill': name,
            'skill_path': str(skill_path.relative_to(SKILLS_ROOT)),
            'tester': 'skill_tester.py',
            'date': datetime.now().isoformat(),
            'profile': profile_name,
            'version': fm.get('version', 'unknown'),
        },
        's_tests': s_results,
        'l_tests': l_results,
        'u_tests': {k: v for k, v in u_results.items() if not k.startswith('_')},
        'dimensions': dimensions,
        'quality_score': quality,
        'rating': rating,
    }

    result_dir = RESULTS_DIR / name
    result_dir.mkdir(parents=True, exist_ok=True)
    result_file = result_dir / f"{datetime.now().strftime('%Y-%m-%d')}.json"
    result_file.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding='utf-8')
    print(f"  Ergebnis gespeichert: {result_file.relative_to(SCRIPT_DIR)}")

    return result


def cmd_batch(profile_name='QUICK', test_type=None, ci_mode=False,
              identifiers=None):
    """Run static tests for all tracked or explicitly supplied skills."""
    if test_type not in (None, 'static'):
        print(f"Batch unterstuetzt nur --type static, nicht: {test_type}")
        return False

    profile = PROFILES['STATIC'] if test_type == 'static' else PROFILES.get(
        profile_name, PROFILES['QUICK'])
    effective_profile = 'STATIC' if test_type == 'static' else profile_name

    try:
        skills = resolve_batch_skills(
            identifiers=identifiers,
            tracked_only=ci_mode and not identifiers,
        )
    except (OSError, subprocess.SubprocessError, ValueError) as exc:
        print(f"Batch konnte Skills nicht bestimmen: {exc}")
        return False

    print(f"\nBatch-Test: {len(skills)} Skills mit Profil {effective_profile}\n")

    results = []
    for skill_path in skills:
        fm_text = (skill_path / "SKILL.md").read_text(encoding='utf-8', errors='replace')
        fm = parse_frontmatter(fm_text)
        name = fm.get('name', skill_path.name)

        s_results = {}
        for test_id in profile['s_tests']:
            if test_id in S_TESTS:
                label, func = S_TESTS[test_id]
                score, detail = func(skill_path)
                s_results[test_id] = {'score': score, 'details': detail}

        s_avg = sum(v['score'] for v in s_results.values()) / len(s_results)
        quality = s_avg  # Nur S-Tests im Batch
        gate_errors = frontmatter_gate_errors(skill_path)
        failed_tests = [
            test_id for test_id, value in s_results.items()
            if value['score'] < 3
        ]
        passed = not gate_errors and not failed_tests
        rating = "OK" if passed else "!!"

        try:
            rel = str(skill_path.relative_to(SKILLS_ROOT))
        except ValueError:
            rel = str(skill_path)
        print(f"  [{rating}] {name:30s} {quality:.1f}/5  ({rel})")
        for error in gate_errors:
            print(f"       Frontmatter: {error}")
        for test_id in failed_tests:
            print(f"       {test_id}: {s_results[test_id]['details']}")

        results.append({
            'skill': name,
            'path': rel,
            'quality': round(quality, 1),
            'passed': passed,
            'gate_errors': gate_errors,
            's_tests': s_results,
        })

    # Gesamtstatistik
    if results:
        avg = sum(r['quality'] for r in results) / len(results)
        good = sum(1 for r in results if r['passed'])
        print(f"\n  Gesamt: {avg:.1f}/5 Durchschnitt, {good}/{len(results)} bestanden")

    if not ci_mode:
        batch_file = RESULTS_DIR / f"batch_{datetime.now().strftime('%Y-%m-%d')}.json"
        batch_file.write_text(json.dumps({
            'date': datetime.now().isoformat(),
            'profile': effective_profile,
            'total': len(results),
            'average': round(avg, 1) if results else 0,
            'results': results,
        }, indent=2, ensure_ascii=False), encoding='utf-8')
        print(f"\n  Batch-Ergebnis: {batch_file.relative_to(SCRIPT_DIR)}")

    return bool(results) and all(result['passed'] for result in results)


def cmd_report(skill_identifier):
    """Zeigt den letzten Testbericht fuer einen Skill."""
    skill_path = find_skill(skill_identifier)
    if not skill_path:
        print(f"Skill nicht gefunden: {skill_identifier}")
        return

    fm_text = (skill_path / "SKILL.md").read_text(encoding='utf-8', errors='replace')
    fm = resolve_frontmatter_fields(parse_frontmatter(fm_text))
    name = fm.get('name', skill_path.name)

    result_dir = RESULTS_DIR / name
    if not result_dir.exists():
        print(f"Keine Testergebnisse fuer '{name}'")
        return

    results = sorted(result_dir.glob("*.json"), reverse=True)
    if not results:
        print(f"Keine Testergebnisse fuer '{name}'")
        return

    latest = json.loads(results[0].read_text(encoding='utf-8'))
    print(json.dumps(latest, indent=2, ensure_ascii=False))


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)

    if not args or args[0] in ('--help', '-h', 'help'):
        print(__doc__)
        return 0

    cmd = args[0]

    if cmd == 'test' and len(args) >= 2:
        skill = args[1]
        profile = 'STANDARD'
        test_type = None

        for i, a in enumerate(args[2:], 2):
            if a == '--profile' and i + 1 < len(args):
                profile = args[i + 1].upper()
            elif a == '--type' and i + 1 < len(args):
                test_type = args[i + 1].lower()

        cmd_test(skill, profile, test_type)
        return 0

    elif cmd == 'batch':
        profile = 'QUICK'
        test_type = None
        ci_mode = False
        identifiers = []
        index = 1
        while index < len(args):
            argument = args[index]
            if argument in ('--profile', '--type'):
                if index + 1 >= len(args):
                    print(f"Wert fehlt fuer {argument}")
                    return 2
                value = args[index + 1]
                if argument == '--profile':
                    profile = value.upper()
                else:
                    test_type = value.lower()
                index += 2
                continue
            if argument == '--ci':
                ci_mode = True
            elif argument.startswith('-'):
                print(f"Unbekannte Option: {argument}")
                return 2
            else:
                identifiers.append(argument)
            index += 1

        passed = cmd_batch(
            profile_name=profile,
            test_type=test_type,
            ci_mode=ci_mode,
            identifiers=identifiers or None,
        )
        return 0 if passed else 1

    elif cmd == 'report' and len(args) >= 2:
        cmd_report(args[1])
        return 0

    elif cmd == 'prompt' and len(args) >= 2:
        # Nur L-Test Prompt generieren
        skill_path = find_skill(args[1])
        if skill_path:
            prompt = generate_l_test_prompt(skill_path)
            if prompt:
                print(prompt)
        else:
            print(f"Skill nicht gefunden: {args[1]}")
            return 1
        return 0

    else:
        print(f"Unbekannter Befehl: {cmd}")
        print("Verfuegbar: test, batch, report, prompt")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
