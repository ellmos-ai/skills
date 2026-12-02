#!/usr/bin/env python3
"""Generic, repository-agnostic privacy scan for tracked text files.

Extracted from `privacy_gate.py` (T-20260825-907516036, DM1=B, 2026-08-25):
this repository's own gate additionally checks skill-specific concerns
(SKILL.md visibility declarations, third-party licensing, forbidden skill
directories) that do not generalize to arbitrary repositories. This module
carries only the repo-agnostic core -- host/account names, local
development paths, concrete home directories, and common secret-token
shapes -- so any git repository can run the same scan via ``--repo <path>``.

Usage:
    python repo_privacy_gate.py --repo <path-to-git-repo>
    python repo_privacy_gate.py            # defaults to cwd
    python repo_privacy_gate.py --repo <path> --allow-legacy MARKETING-LOG.txt
    python repo_privacy_gate.py --repo <path> --legacy-baseline-file legacy.txt

Legacy baseline option (T-20261101-623568859):
    New ``MARKETING-LOG.txt`` / ``STATUS-LOG.txt`` files are hard-blocked by
    default to match the push hook. Repositories that carry an existing legacy
    ``MARKETING-LOG.txt`` can pass its exact relative path via ``--allow-legacy``
    or a newline-delimited ``--legacy-baseline-file`` so only those explicit
    legacy paths downgrade to a non-blocking warning while newly added logs
    remain blocked.

Scope: git-tracked text files only (respects .gitignore via `git ls-files`).
Exit code 0 = clean, 1 = findings, 0 with a skip message = not a git repo.

When to use (T-20260825-907516036, DM1=B): run this before flipping any
repository's visibility from private to public, and specifically on
borderline `DECISIONS.md`-style files (architecture-decision records that
mix genuinely public rationale with host paths, account names, or other
operational detail) -- the analysis behind that ticket found DECISIONS.md
files to be exactly this kind of grey area. A clean run is evidence, not a
guarantee: the pattern set is deliberately small (host/account names,
`_Local_DEV`/home paths, common secret-token shapes) and will not catch
everything a human reviewer would. Note the observed limitation from this
extraction's own smoke test: repositories that document their OWN canonical
`_Local_DEV` clone path as a matter of local convention (this ecosystem's
Plan-D pattern) will legitimately trip the "host-scoped local development
path" check in their own architecture docs -- that is an expected true
positive for this pattern, not a bug, and such repos should either treat it
as accepted noise or phrase the convention without the literal path.

Self-scan note (T-20260830-412369231): running THIS generic scan directly on
the skills repository itself flags files under ``testing/`` -- the gate's own
detection patterns (this module, ``skill_tester.py``) and the deliberately
"private-looking" positive fixtures in ``test_privacy_gate.py``/
``test_repo_privacy_gate.py`` (e.g. ``C:\\Users\\Alice``). These are expected
true positives of the pattern set, not leaks. The authoritative self-scan for
this repository is ``privacy_gate.py``, whose reviewed, per-file
``CONTENT_SCAN_EXCLUSIONS`` allowlist covers exactly those files with reasons;
this generic module intentionally stays strict (fail-closed) for arbitrary
repositories and takes no default exclusions.
"""

from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

TEXT_SUFFIXES = {
    ".css", ".csv", ".html", ".ini", ".js", ".json", ".md", ".mjs",
    ".py", ".sh", ".svg", ".toml", ".ts", ".txt", ".yaml", ".yml",
}

ALLOWED_HOME_SEGMENTS = {
    "<user>", "<username>", "<user_home>", "%userprofile%", "${home}",
    "$home", "$userprofile", "...", "…", "public", "runner", "test",
    "user", "username", "|",
}
# On Windows, "user" is not a placeholder that can be trusted in general: a
# real Windows account can literally be named "User" (observed on this
# ecosystem's own hosts, 2026-08-23), which makes C:\Users\User\... a
# concrete path that merely looks generic. Treating it as a placeholder
# would make the check systematically blind on such hosts. Under POSIX,
# /home/user stays allowed: it is an established documentation convention.
ALLOWED_WINDOWS_HOME_SEGMENTS = ALLOWED_HOME_SEGMENTS - {"user", "username"}

CONTENT_PATTERNS = {
    "host-scoped device name": re.compile(
        r"\b(?:ASUS|WORKSTATION|DESKTOP|LAPTOP|MACSTUDIO)-"
        r"[A-Z0-9][A-Z0-9-]*\b"
    ),
    "host-scoped local development path": re.compile(
        r"(?i)(?:file:///)?[A-Z]:[\\/]+_Local_DEV(?:[\\/]|$)"
    ),
    "GitHub token": re.compile(r"\b(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b"),
    "OpenAI-style key": re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{20,}\b"),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    # Tailscale's CGNAT range (100.64.0.0/10, RFC 6598) is the address a
    # concrete Tailscale device gets. A real one identifies a specific
    # private machine on the author's tailnet (found in open-compute-bridge,
    # T-20260927-285118525) -- unlike the surrounding "100.x.x.x" prose
    # placeholder already used elsewhere in that same doc, which stays
    # unmatched because it has no digits after the dots.
    "Tailscale CGNAT address": re.compile(
        r"\b100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d{1,3}\.\d{1,3}\b"
    ),
}

#: A `file://` link naming a path this repo cannot ship is the same leak as a
#: bare local path, just placeholder-dressed (e.g. `file:///<USER_HOME>/...`)
#: so it slips past WINDOWS_HOME/POSIX_HOME, which only fire on a *concrete*
#: home segment. Found in letter-hooker/automation-self-care
#: (T-20260927-285118525): links to letter-hook docs that were never added to
#: the repo, so the public skill points readers at files nobody else has.
FILE_LINK = re.compile(r"file:///([^\s)\]\"']+)")


def unresolvable_file_links(text: str, tracked_posix_paths: frozenset[str]) -> list[str]:
    """Returns each `file://` link in *text* whose tail (its last two path
    segments) matches no file this repo actually tracks -- i.e. a dependency
    the repo claims but does not ship, placeholder or not."""
    findings = []
    for match in FILE_LINK.finditer(text):
        link = match.group(0)
        segments = [s for s in re.split(r"[\\/]+", match.group(1)) if s]
        if len(segments) < 1:
            continue
        tail = "/".join(segments[-2:]) if len(segments) >= 2 else segments[-1]
        if not any(p == tail or p.endswith("/" + tail) for p in tracked_posix_paths):
            findings.append(link)
    return findings

WINDOWS_HOME = re.compile(r"(?i)(?:file:///)?[A-Z]:[\\/]+Users[\\/]+([^\\/\s\"'`]+)")
POSIX_HOME = re.compile(r"(?i)(?:^|[\s(\"'`])/(?:home|Users)/([^/\s\"'`)]+)")

# Internal agent/process filenames that must never be tracked in ANY repo,
# public or private (T-20260926-510472849): they are agent working notes, not
# project content, and existing checks only catch a handful of exact names
# (GITHUB-POLICY.md SS3) -- a slightly renamed sibling (STORE_CONTRACT.md next
# to the already-forbidden STORE_READINESS.md) walks straight past an exact
# match. These are patterns, not a fixed list, so a new "<X>-LOG.txt" or
# "<X>_STATUS_*.md" convention is caught without editing this file again.
# Genuinely useful project docs (CI_CONTRACT.md, PRODUCT_BOUNDARIES.md) are
# deliberately NOT here -- they document behavior for readers, not agent state.
FORBIDDEN_INTERNAL_FILENAME_PATTERNS = {
    "agent findings log": re.compile(r"(?i)(?:^|/)BEFUNDE\.md$"),
    "agent marketing/status log": re.compile(r"(?i)(?:^|/)[A-Z0-9_-]*(?:MARKETING|STATUS)-LOG\.txt$"),
    "agent daily-care runbook": re.compile(r"(?i)(?:^|/)[A-Z0-9_]*_DAILY_CARE\.md$"),
    "agent task-status snapshot": re.compile(r"(?i)(?:^|/)TASKPLAN_STATUS_.*\.md$"),
    "release/store internal state doc": re.compile(r"(?i)(?:^|/)STORE_(?:CONTRACT|READINESS)\.md$"),
    # Narrowed 2026-09-26 (T-20260926-510472849 rollout): a bare _WARTUNG/
    # match also caught legitimate maintenance SCRIPTS some repos keep there
    # (generate_store_screenshots.py, check_store_readiness.py) -- only the
    # "staging" subpath (copied build output: msix_staging/, AppxManifest,
    # icons) is the actual build artifact this pattern targets.
    "build/packaging staging directory": re.compile(r"(?i)(?:^|/)_STAGING/|(?:^|/)_WARTUNG/[^/]*staging[^/]*/"),
}

# Warn, never block:
# - RUNTIME_DAILY_CARE.md (SoftwareCenter): a real, triple-linked migration/
#   ops contract doc, not agent scratch state (team-lead correction 2026-09-26,
#   matching internal_file_push_guard.py sha 5410800).
#
# Note (T-20261101-623568859): "agent marketing/status log" was removed from
# WARN_ONLY_LABELS so newly added MARKETING-LOG.txt / STATUS-LOG.txt files are
# hard-blocked by default, matching the push hook. Pre-existing legacy files
# can still be exempted explicitly per-path via legacy_baseline / --allow-legacy.
WARN_ONLY_LABELS = {
    "agent daily-care runbook",
}

LEGACY_BASELINABLE_LABELS = frozenset({
    "agent marketing/status log",
})


def git_lines(repo_root: Path, *arguments: str) -> list[str]:
    completed = subprocess.run(
        ["git", *arguments],
        cwd=repo_root,
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return [line for line in completed.stdout.splitlines() if line]


def tracked_ignored_files(repo_root: Path, allowed: frozenset[str] = frozenset()) -> list[str]:
    return [
        path
        for path in git_lines(repo_root, "ls-files", "-ci", "--exclude-standard")
        if path not in allowed
    ]


def tracked_text_files(
    repo_root: Path, exclusions: frozenset[str] = frozenset()
) -> list[Path]:
    result = []
    for relative in git_lines(repo_root, "ls-files"):
        path = repo_root / relative
        if (
            relative not in exclusions
            and path.is_file()
            and path.suffix.lower() in TEXT_SUFFIXES
        ):
            result.append(path)
    return result


def concrete_home_matches(text: str) -> list[str]:
    findings = []
    for pattern, allowed in (
        (WINDOWS_HOME, ALLOWED_WINDOWS_HOME_SEGMENTS),
        (POSIX_HOME, ALLOWED_HOME_SEGMENTS),
    ):
        for match in pattern.finditer(text):
            segment = match.group(1).lower()
            if segment not in allowed and not segment.startswith(("<", "{", "$", "%")):
                findings.append(match.group(0).strip())
    return findings


def content_findings(path: Path, tracked_posix_paths: frozenset[str] = frozenset()) -> list[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    findings = []
    homes = concrete_home_matches(text)
    if homes:
        findings.append(f"concrete user-home path: {homes[0]}")
    for label, pattern in CONTENT_PATTERNS.items():
        if pattern.search(text):
            findings.append(label)
    for link in unresolvable_file_links(text, tracked_posix_paths):
        findings.append(f"unresolvable local file reference: {link}")
    return findings


def _normalize_relpath(raw: str) -> str:
    cleaned = raw.strip().replace("\\", "/")
    while cleaned.startswith("./"):
        cleaned = cleaned[2:]
    return cleaned


def load_legacy_baseline(baseline_file: Path) -> frozenset[str]:
    """Reads newline-delimited relative paths for legacy marketing/status logs."""
    entries: list[str] = []
    for line in baseline_file.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        normalized = _normalize_relpath(stripped)
        if normalized:
            entries.append(normalized)
    return frozenset(entries)


def warning_findings(
    repo_root: Path,
    legacy_baseline: frozenset[str] = frozenset(),
) -> list[str]:
    """Non-blocking hints: tracked files matching WARN_ONLY_LABELS or an
    explicitly baselined legacy marketing/status log."""
    normalized_baseline = frozenset(_normalize_relpath(p) for p in legacy_baseline)
    warnings = []
    for relative in git_lines(repo_root, "ls-files"):
        for label, pattern in FORBIDDEN_INTERNAL_FILENAME_PATTERNS.items():
            if not pattern.search(relative):
                continue
            if label in WARN_ONLY_LABELS:
                warnings.append(f"{relative}: {label} (informational only, not blocking)")
            elif label in LEGACY_BASELINABLE_LABELS and relative in normalized_baseline:
                warnings.append(f"{relative}: {label} (legacy baseline exception, not blocking)")
    return warnings


def run_generic_gate(
    repo_root: Path,
    content_scan_exclusions: frozenset[str] = frozenset(),
    allowed_tracked_ignored: frozenset[str] = frozenset(),
    legacy_baseline: frozenset[str] = frozenset(),
) -> list[str]:
    """Runs the repo-agnostic checks and returns a flat list of BLOCKING findings.

    See warning_findings() for the non-blocking WARN_ONLY_LABELS and explicit
    legacy-baseline hints.
    """
    normalized_baseline = frozenset(_normalize_relpath(p) for p in legacy_baseline)
    errors = []
    tracked = git_lines(repo_root, "ls-files")
    tracked_posix_paths = frozenset(tracked)
    for path in tracked_ignored_files(repo_root, allowed_tracked_ignored):
        errors.append(f"tracked although ignored: {path}")
    for relative in tracked:
        pattern = CONTENT_PATTERNS["host-scoped device name"]
        if pattern.search(relative):
            errors.append(f"{relative}: host-scoped device name in tracked path")
        for label, forbidden in FORBIDDEN_INTERNAL_FILENAME_PATTERNS.items():
            if label in WARN_ONLY_LABELS:
                continue
            if label in LEGACY_BASELINABLE_LABELS and relative in normalized_baseline:
                continue
            if forbidden.search(relative):
                errors.append(f"{relative}: {label} -- must not be tracked (git rm --cached, add to .gitignore)")
    for path in tracked_text_files(repo_root, content_scan_exclusions):
        relative = path.relative_to(repo_root).as_posix()
        for finding in content_findings(path, tracked_posix_paths):
            errors.append(f"{relative}: {finding}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repo", type=Path, default=Path.cwd(),
        help="Path to the git repository root to scan (default: cwd)",
    )
    parser.add_argument(
        "--allow-legacy",
        action="append",
        default=[],
        metavar="RELPATH",
        help="Explicitly exempt a pre-existing legacy MARKETING-LOG.txt/STATUS-LOG.txt path (non-blocking warning only)",
    )
    parser.add_argument(
        "--legacy-baseline-file",
        type=Path,
        metavar="PATH",
        help="File listing pre-existing legacy marketing/status log paths (one relative POSIX path per line)",
    )
    args = parser.parse_args(argv)
    repo_root = args.repo.resolve()

    if not (repo_root / ".git").exists():
        print(f"Privacy gate skipped: {repo_root} is not a git repository root.")
        return 0

    baseline_entries = {_normalize_relpath(p) for p in args.allow_legacy if _normalize_relpath(p)}
    if args.legacy_baseline_file is not None:
        baseline_entries |= load_legacy_baseline(args.legacy_baseline_file)
    legacy_baseline = frozenset(baseline_entries)

    warnings = warning_findings(repo_root, legacy_baseline=legacy_baseline)
    for warning in warnings:
        print(f"WARNING (non-blocking): {warning}")

    errors = run_generic_gate(repo_root, legacy_baseline=legacy_baseline)
    if errors:
        print(f"Privacy gate failed for {repo_root}:")
        for error in errors:
            print(f"- {error}")
        if (repo_root / "testing" / "privacy_gate.py").is_file():
            # The self-scan note in this module's docstring explains why these
            # hits are expected -- but nobody reads a docstring after a line
            # that says FAILED. Twice now this output has been reported as a
            # defect ("the gate blocks itself"), each time costing a round of
            # investigation. One line here, no change in behaviour: this module
            # stays strict and exit 1 for arbitrary repositories, which is the
            # whole point of it.
            print(
                "\nNOTE: this repository ships its own reviewed gate. For it, "
                "testing/privacy_gate.py is authoritative -- its "
                "CONTENT_SCAN_EXCLUSIONS allowlist covers the gate's own "
                "detection patterns and the deliberately private-looking test "
                "fixtures. Hits in testing/ are expected true positives of the "
                "pattern set, not leaks (see the self-scan note in this "
                "module's docstring). This module is the GENERIC scanner for "
                "arbitrary repositories and takes no default exclusions."
            )
        return 1
    print(
        f"Privacy gate passed for {repo_root}: no tracked private paths, "
        "known hosts, or token patterns."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
