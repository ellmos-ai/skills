---
name: github-repo-care
version: 1.5.0
type: protocol
author: Lukas Geiger + Codex
created: 2026-06-18
updated: 2026-11-28
aliases: [github-pflege, repo-veroeffentlichen, repo-release, privacy-gate, release-gate]
description: "Use when publishing, releasing, or initializing a GitHub repository according to rigorous open-source governance standards (e.g. 'publish new repo', 'prepare GitHub release', 'audit repo metadata and privacy', /github-repo-care). Sets up proper gitignore, enforces privacy checks, and validates README, badges, llms.txt, and release tags. Do NOT use for routine recurring maintenance of live repos (use surface-after-care)."
standalone: true
anthropic_compatible: true
bach_compatible: true
bach_origin: false
category: dev
tags: [github, repo, release, privacy, i18n, marketing, ci, documentation]
language: en
status: active
dependencies: {'tools': ['git', 'gh', 'rg'], 'services': ['GitHub'], 'protocols': [], 'python': []}
provenance: {'origin': 'custom', 'origin_path': '~/.codex/skills/github-repo-care/', 'origin_version': '1.0.0', 'origin_repo': None, 'last_sync_from_origin': '2026-06-18', 'last_sync_to_origin': None, 'local_changes_since_sync': False}
---


<img src="banner.png" width="100%" alt="github-repo-care banner">

> **English** — Official English version of `github-repo-care`.

# GitHub Repo Care — Publish and Maintain Repositories Cleanly (English)

## When To Use

Use this skill when a GitHub repository needs to be created, published, released, audited, or maintained. It is especially important before the first public push, for release tags, repository metadata, organization profiles, and privacy checks.

Do not use it for pure implementation work without a GitHub publication step. Finish the relevant development or debugging workflow first, then activate this skill for publication.

## Core Rule

Prepare the repository before the first public push. A correct `.gitignore`, privacy gate, license, README, metadata, and release story are much cheaper before public history exists.

## Workflow & Execution Steps

1. **Read local rules.** Check `AGENTS.md`, `CLAUDE.md`, `START.md`, release policy, naming policy, and lock policy when present.
2. **Check locks.** If `LOCK.txt` or a matching `LOCK.*.txt` is active, do not edit that scope.
3. **Fix the repository identity & run the naming gate.** Confirm name, organization, visibility, license, and one-sentence purpose. **Mechanical naming gate for new creations (`[U 2026-11-21]`):** Check case-insensitively that any **new** repository, package, or module name does not contain `ellmos` (`python -c "import sys; s=sys.argv[1]; sys.exit(1 if 'ellmos' in s.lower() else 0)" "<slug>"`). On a match, **stop immediately** and point to the local naming/namespace registry or a cleared replacement name (existing `ellmos-*` repos and the background `ellmos-ai` organization remain grandfathered).
4. **Create `.gitignore` before `git add`.** Exclude secrets, local data, databases, build output, virtual environments, caches, IDE files, and private notes.
5. **Add public basics.** Typical files: `README.md`, `LICENSE`, `CHANGELOG.md`, `SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SKILL.md`, `llms.txt`, `llm.txt`, and CI. Provide a machine-readable installation aid in `llms.txt`/`SKILL.md` (prerequisites, install command, verification command, minimal example).
6. **Write the README for discovery.** First viewport: purpose, installation (including a section `Mit deinem LLM installieren / Install with your LLM` with a copyable, safe installation prompt in a ` ```text ` code block without `curl|sh` pipes), usage, privacy model, project layout, license, and canonical repository name.
7. **Add visual signals.** Add a banner, logo, or screenshot when it makes the project easier to understand. Avoid generic decoration when a real product image or clear concept image is possible.
8. **Plan i18n deliberately.** Minimum: English plus the project language. Preferred standard set for user-facing modules: German, English, Spanish, Simplified Chinese, Japanese, and Russian.
9. **Run tests and smokes.** Verify locally before claiming success or creating a release.
10. **Run the privacy gate.** Check the staged/tracked set for secrets, local paths, PII, `.env`, databases, private documents, generated artifacts, and mojibake.
11. **Commit and push.** Commit only after the gate passes. Then create or connect the GitHub repository, push, and verify remote status.
12. **Set metadata.** Check description, topics, homepage, visibility, and default branch.
13. **Create the release.** Create the tag and GitHub release; verify CI for both branch and tag.
14. **Update discovery surfaces.** Link from the organization profile, `llms.txt`, central registries, local module indexes, and ecosystem READMEs. **Publish ⇒ profile page (T-20260926-796851315):** if the repo has a banner, check mechanically whether it's already on the org profile page (`<org>/.github/profile/README.md`) — `python org_profile_gate.py --org <org>` (`.AI/.SKILLS/testing/`). If missing, the script emits a ready-to-paste markdown snippet.
    **Star your own repo (T-20260926-299328659):** aftercare checks whether the account itself has already starred each own public repo, and stars it if not — via your own GitHub-care tool, if you have one (path and invocation from local config, e.g. a `--self-star` flag: without a repo argument, a catch-up run across all configured orgs; with one, a single-repo run right after this publish). Never auto-unstar.
    **Stargazer care:** follow new stargazers and star back their best project when the quality is genuinely there — if your GitHub-care tool already has a reciprocity module, use it (scores thematic relevance and suggests star-back/invite/review/skip; executes the following with rate caps, cooldown, and a dry-run/apply/confirm safety net). Don't rebuild it if it already exists; the module logs its own decisions. Never auto-unfollow or auto-unstar.
15. **Final verification.** Check the remote README, release page, topics, CI, and links.

## Privacy Gate

Search the staged or tracked set, not only the visible working tree.

```bash
git diff --cached --check
git ls-files
rg -n "C:\\\\Us[e]rs\\\\|C:/Us[e]rs/|/c/Us[e]rs/|s[k]-[A-Za-z0-9]|gh[p]_|gh[o]_|API[_-]?KEY|TO[K]EN|PASS[W]ORD|SEC[R]ET|\\x{C3}|\\x{C2}|\\x{FFFD}" .
```

For public modules, also document a `RELEASE_GATE.md` or equivalent gate: date, checked commands, result, remaining warnings, and intentional exceptions. If a secret was ever committed, deleting it from `HEAD` is not enough; rotate the secret.

**Check linked repos for visibility.** A path/token scan does not find links
to private GitHub repos in public READMEs (reference case
T-20260926-820252321: `ellmos-ai/ellmos-core` sat unnoticed in a README
table even though that repo is private). If present in the repo, run the
reusable check:

```bash
python testing/repo_link_visibility_gate.py --repo .
```

The check fails open only on genuine uncertainty (network outage, rate limit
403/429 -- only a hint, never a block); a 404 blocks just like a confirmed
`private: true`, since both mean the link is unresolvable for outsiders
(private or nonexistent). Without this script (repo has no copy of the check): spot-
check every sibling/third-party repo link in the README with
`gh api repos/ORG/REPO --jq .private`.

## GitHub Metadata

After the push, set metadata and release data explicitly.

```bash
gh repo edit ORG/REPO --description "Short concrete description" \
  --add-topic local-first --add-topic python --add-topic llm
git tag -a v1.0.0 -m "v1.0.0"
git push origin v1.0.0
gh release create v1.0.0 --repo ORG/REPO --title "v1.0.0" --notes "..."
```

Then verify:

```bash
gh repo view ORG/REPO --json nameWithOwner,visibility,description,repositoryTopics,url
gh release view v1.0.0 --repo ORG/REPO --json tagName,url,isDraft,isPrerelease
gh run list --repo ORG/REPO --limit 5
```

If CI is red after a release, the repository is not cleanly published yet. For a just-created initial release, immediately and intentionally moving the fresh tag to the corrected commit is acceptable.

## Common Mistakes

| Mistake | Fix |
|---|---|
| `.gitignore` is added after `git add` | Unstage first, fix ignore rules, then add again |
| README is monolingual although the UI or skill is multilingual | Add language links or localized READMEs |
| No banner, topics, or description | Add discovery assets before announcement |
| Release tag exists, but CI is red | Fix CI and verify the new run |
| Organization README is updated, but `llms.txt` is missed | Update both human and machine-readable surfaces |
| Local path appears in public docs | Replace it with relative paths or generic examples |
| Public repo contains a test database or notebook inbox | Remove it from tracking, add ignore rules, rerun the gate |

## Final Checklist

- [ ] Local rules and locks checked.
- [ ] Naming gate passed for new creations (no `ellmos` in new repo/package names; existing names grandfathered).
- [ ] `.gitignore` existed before the first add.
- [ ] Public docs, license, security, contributing, changelog, `SKILL.md`, `llms.txt` (with a machine-readable installation aid), and `llm.txt` present.
- [ ] README includes repo name, purpose, installation (including the copyable section `Mit deinem LLM installieren / Install with your LLM`), usage, privacy, and license.
- [ ] i18n expectation met.
- [ ] Banner, logo, or screenshot present when useful.
- [ ] Tests and smokes pass.
- [ ] Privacy, path, secret, database, and mojibake scans clean.
- [ ] GitHub description, topics, tag, release, and CI verified.
- [ ] Organization profile, registry, and ecosystem links updated.
- [ ] Has a banner? `org_profile_gate.py --org <org>` ran with no finding for this repo.

## Changelog

### 1.5.0 (2026-11-28)
- Reinstated the LLM installation aid standard: step 5 (`SKILL.md`, `llm.txt`, machine-readable installation aid in `llms.txt`/`SKILL.md`), step 6 (README section `Mit deinem LLM installieren / Install with your LLM`) and both checklist items. The 2026-10-31 state had remained in a local version that was never taken over and is brought back here; zipper-merged with the naming gate from 1.4.0 (DE and EN, other language versions follow separately).

### 1.4.0 (2026-11-22)
- Added the mechanical naming gate for new creations to Step 3 and the final checklist (case-insensitive check rejecting `ellmos` in new repo/package names with hint, while keeping existing repos/org grandfathered).

### 1.3.2 (2026-11-22)
- Language notice corrected

### 1.3.1 (2026-09-27)
- Docs fix: the 404 semantics in the privacy-gate description were wrong.
  Per `testing/repo_link_visibility_gate.py`, a 404 (private or nonexistent)
  blocks just like a confirmed `private: true`; fail-open only applies to
  network outages and rate limits (403/429). Corrected in the Privacy Gate
  section and the 1.2.0 changelog entry.

### 1.3.0 (2026-09-27)
- Extended step 14 (T-20260926-299328659, user request): check/set the account's own
  star on its own public repos, plus stargazer care (follow + quality star-back), via
  your own GitHub-care tool if you have one -- no specific tool prescribed. Never
  auto-unfollow or auto-unstar.

### 1.2.0 (2026-09-26)
- New privacy-gate step (T-20260926-820252321): check linked GitHub repos for
  visibility (`testing/repo_link_visibility_gate.py --repo .`, fails open on
  network outages/rate limits, blocks on 404 and on a confirmed
  `private: true`).
  Reference case: `ellmos-ai/ellmos-core` (a private repo) sat unnoticed in a
  README table.

### 1.1.0 (2026-09-26)
- Added the "Publish ⇒ profile page" step (T-20260926-796851315): a repo with a banner must be
  checked against its org's profile README (`<org>/.github/profile/README.md`), mechanically via
  `.AI/.SKILLS/testing/org_profile_gate.py`, not left to memory. Anlass: zombie-killer-tray's
  banner never made it onto the dev-bricks org page after publication.

### 1.0.0 (2026-06-18)
- Created initial repository care and publication protocol.