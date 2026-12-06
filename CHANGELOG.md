# Changelog

## [Unreleased] - 2026-11-29

- Packaging: `pip install .[dev]` works again (SPDX `license = "MIT"`, `setuptools>=77.0.0`, `packages = []`, new `dev` extra with pytest, jsonschema and ruff).
- Hygiene: `MARKETING-LOG.txt` is no longer tracked (internal agent log, now in `.gitignore`); the badge, `llms.txt` entry, project URL and the tests that referred to it are removed, and the repo privacy gate treats a tracked marketing/status log as a blocking finding.
- Hygiene: the `decision-draw` examples (short and detailed form, German and English) now use a fictitious club-website case instead of real internal decisions; `github-repo-care` and `repo-publish-check` no longer name a private repo or internal folders.
- Hygiene: the `decision-path` example graph and its node-ID rule (German and English) use the same fictitious club-website case instead of an excerpt of real internal decisions.

- Docs: `skill-extractor` (all language versions) and `agent-config-sync` name the current `skill_sync.py` command form (`deploy --provider claude <name>`; writing needs `--apply --confirm DEPLOY`).

## [Unreleased] - 2026-11-15

- **Trigger first in the skill list:** Claude Code caps every entry of the skill list and, on overflow of the total budget, drops whole descriptions of the least-used skills (code.claude.com/docs/en/skills, "Skill descriptions are cut short"). Rule added: the trigger ("Use when ..." with 2-3 example phrasings) belongs in the first 250 characters of the `description` (`docs/CONVENTIONS.md`, `ellmos-skill-creator` 0.3.1). `testing/skill_frontmatter_gate.py` additionally reports skills whose trigger starts only after the first 250 characters (`skills_ausloeser_zu_spaet`, a hint that never blocks). No existing description is changed here.

## [Unreleased] - 2026-11-03

- Restrict review-sandbox cleanup to its own registered worktrees using non-forced `git worktree remove`; preserve unrelated unavailable worktree registrations instead of pruning the repository globally. Refuse cleanup from inside the sandbox and preserve Git-locked checkouts. Add real Git regression fixtures for these safety boundaries; version remains unchanged.

## [Unreleased] - 2026-10-25

- Add an optional standalone native decision-draw viewer with source/hash/revision-bound submissions, explicit full selection confirmation, collision-safe `_decided.json` output, cooperative consumer fences, safe Undo and verified copyable handoff prompts. Keep canonical register writes in decision-briefing Phase 4.

- Add the optional draw field `preselect` (`accept` default, `none`) to the decision-draw viewer: with `none` no branch is pre-answered and Submit is refused until every branch has an explicit + or −. The default consent-as-draft preselection is unchanged. Three consent gaps are closed: every branch starts expanded and Submit is refused while a branch was never displayed; with `preselect: none`, `draft_choices` are only accepted after a real withdrawal; Submit first asks "Wirklich absenden?" (default No) naming how many branches are unchanged preselections and listing the nodes marked with the new optional node field `sensitive`.

- **`skills/third-party/grilling` absorbs `grill-me`**: The thin entry point `skills/third-party/grill-me` (body: "Call the Skill tool with grilling") is removed at the user's request; its phrase triggers ("grill me", "grill-me") now live in the `grilling` description. The native `/grill-me` command is removed; `/grilling` replaces it (a description registers no alias command). `grilling` becomes an improved fork with a "Local additions" section (seed the tree from recorded decisions, write answers down before the next round, pause on interruptions, one reason per recommendation, show measured facts, ask in the user's language, close with a ledger). The upstream body stays unchanged above that heading. READMEs, `THIRD_PARTY_LICENSES.*` and `ellmos-skill-creator` no longer list `grill-me`.

## [Unreleased] - 2026-10-09

- **`music-composer` 1.1.0: score mode (2026-10-18)**: new `score/` folder with a hand-written-score pipeline for video music (speech map, bar grid, score -> notes/audio/MIDI, fixed level steps without ducking, novelty proof, check tools), a neutral example speech map and example march score, and `tests/test_score_mode.py` (skipped without numpy/scipy). The storyline mode (`compose_music.py`) is unchanged and now documented as the sketch mode with its known limit. Package version stays frozen at `1.4.4`; `registry/components.json` and `SKILLS-MAP.md` regenerated with the repo generators.
- **Eleven-language README navigation and link validation**:
  - Expanded the full README editions and language-count labels to EN, DE, ES, ZH, JA, RU, FR, HI, AR, BN, and PT. `README_EN.md` remains the English redirect.
  - Corrected all 265 skill links in the five new editions to their tracked localized skill files and rebound their Worldset source hashes to the updated English README.
  - Extended the README language-link gate and regression coverage to all eleven editions while preserving the `1.4.4` version freeze.

- **Technical Hygiene, Dependabot Lifecycle Automation, Multi-Host OS Defense & Contract Hardening (Pfad A)**:
  - Version freeze maintained strictly at `1.4.4` (no version bumping during Pfad A maintenance).
  - Provisioned `.github/dependabot.yml` for automated weekly updates of `github-actions` and `pip` dependencies (Europe/Berlin timezone, limit: 3 PRs, `dependencies` & `github-actions` / `python` labels), closing the Dependabot monitoring gap for `ellmos-ai/skills`.
  - Added `dependencies` (#0366d6), `github-actions` (#24292e), and `python` (#3572a5) labels to `.github/labels.yml` for seamless integration with `label-sync.yml` and `dependabot.yml`.
  - Hardened `.github/workflows/stale.yml` with concurrency group (`cancel-in-progress: true`) for uniform lifecycle protection across all CI workflows.
  - Reinforced multi-host OS and filesystem defense in `.gitignore` with `thumbs.db` (lowercase), `Desktop.ini` (capitalized), and `ehthumbs_vista.db`.
  - Re-audited Level 1 SBOM plain-text companion `THIRD_PARTY_LICENSES.txt` and `THIRD_PARTY_LICENSES.md` Stand 2026-10-09 across all 10 runtime invariants (`INV-LOCAL-01` to `INV-SLA-10`), unprivileged `RunAsInvoker` non-elevation (`INV-UNPRIV-03`), 0% copyleft guarantee, § 521 BGB statutory liability limitation (*Gefälligkeitsrecht*), and 48h Security Response SLA.
  - Synchronized documentation badges, `llms.txt` context index (`Last-checked: 2026-10-09`), and local `MARKETING-LOG.txt` Pfad A audit ledger.
  - Expanded automated contract test suite in `testing/test_metadata.py` with new assertions validating `.github/dependabot.yml` configuration, `.github/labels.yml` dependabot labels, `.gitignore` multi-host OS patterns, and 2026-10-09 audit currency across all manifests.

## 2026-10-03

- **Technical Hygiene, Bilingual Contributing Guidelines, Multi-Host Sync Defense & Contract Hardening (Pfad A)**:
  - Version freeze maintained strictly at `1.4.4` (no version bumping during Pfad A maintenance).
  - Introduced bilingual `CONTRIBUTING.md` guidelines (EN/DE) with full specification of all 10 governance and runtime invariants (`INV-LOCAL-01` to `INV-SLA-10`), unprivileged `RunAsInvoker` user-mode non-elevation (`INV-UNPRIV-03`), Plan D local development workflow, quality gates, § 521 BGB statutory liability limitation (*Gefälligkeitsrecht*), and 48h Security Response SLA.
  - Hardened `.gitignore` against multi-host Ideapad collisions (`*-IDEAPAD*`), extended multi-agent lock patterns (`LOCK.dev.*`, `LOCK.antigravity.*`, `LOCK.bugsearch.*`), task planning files (`TASKPLAN_*.md`, `*-TASKPLAN*`), OS artifacts (`ehthumbs.db`), editor swap files (`*.swo`, `*.swp`), and test temp directories (`.pytest_temp/`, `.pytest_tmp*/`).
  - Extended PEP 621 metadata in `pyproject.toml` with `Contributing`, `Plain-Text Licenses`, and `Level 1 SBOM` URLs under `[project.urls]`, and extended `[tool.pytest.ini_options]` `norecursedirs` with `.hypothesis`, `.turbo`, `.nyc_output`, `.tox`, and `.pytest_temp`.
  - Re-audited Level 1 SBOM plain-text companion `THIRD_PARTY_LICENSES.txt` and `THIRD_PARTY_LICENSES.md` Stand 2026-10-03 across all 10 runtime invariants, unprivileged non-elevation, and 0% copyleft guarantee, linking to `CONTRIBUTING.md`.
  - Synchronized documentation badges, `llms.txt` context index (`Last-checked: 2026-10-03`), and local `MARKETING-LOG.txt` Pfad A audit ledger.
  - Expanded contract test suite in `testing/test_metadata.py` with new assertions validating `CONTRIBUTING.md` parity, `.gitignore` multi-host hardening, PEP 621 URLs, and 2026-10-03 audit currency across all manifests.

## 2026-10-01

- **Repository Discoverability, Visual Architecture, Level 1 SBOM Re-Audit & Test Parity (Pfad B)**:
  - Version freeze maintained strictly at `1.4.4` (no version bumping during Pfad A/B maintenance).
  - Full test suite baseline verified: 455 passed and 186 subtests passed across all test suites (100% green).
  - Re-audited Level 1 SBOM plain-text companion `THIRD_PARTY_LICENSES.txt` and `THIRD_PARTY_LICENSES.md` Stand 2026-10-01 across all 10 governance and runtime invariants (`INV-LOCAL-01` to `INV-SLA-10`).
  - Re-verified Zero-Copyleft isolation guarantee (100% Python standard library core runtime, zero external runtime dependencies, permissive open-source stack) and unprivileged `RunAsInvoker` non-elevation certification (`INV-UNPRIV-03`).
  - Re-validated 18-point bilingual Quick Navigation and reciprocal dual HTML anchor parity (`<a id="sec-01"></a>`..`<a id="sec-18"></a>`) across `README.md` and `README_de.md`.
  - Re-validated Section 05 ASCII Four-View Architectural Topology projection across EN/DE (Runtime Dispatch & Discovery Plane, Multi-Agent Client Integration Layer, Governance & Security Boundary, Domain Topology & Skill Anatomy).
  - Re-confirmed binding 48-Hour Response SLA and statutory limitation under § 521 BGB (Gefälligkeitsrecht) in Section 18 and `SECURITY.md`.
  - Synchronized documentation badges, `llms.txt` context index (`Last-checked: 2026-10-01`), and local `MARKETING-LOG.txt` Pfad B audit ledger.
  - Synchronized contract test suite in `testing/test_metadata.py` verifying 2026-10-01 audit recency across all documentation, metadata, and licensing manifests.

## 2026-09-29

- **Repository Discoverability, Visual Architecture, 18-Point Navigation Parity & Level 1 SBOM Companion (Pfad B)**:
  - Version freeze maintained strictly at `1.4.4` (no version bumping during Pfad A/B maintenance).
  - Synchronized test execution baseline across documentation and metadata: Pytest suite expanded to 455 passing tests and 186 passing subtests (100% green).
  - Introduced Section 05: ASCII Four-View Architectural Topology in `README.md` and `README_de.md` detailing Runtime-Dispatch, Multi-Agent Clients, Governance Boundaries, and Domain Topology.
  - Expanded Quick Navigation to 18 points with full bilingual parity and dual anchor tags (`sec-01` to `sec-18` plus semantic IDs) across `README.md` and `README_de.md`.
  - Added dedicated Section 15: Governance & Runtime Invariants Matrix with 10 runtime invariants (`INV-LOCAL-01` to `INV-SLA-10`).
  - Added plain-text Level 1 SBOM companion file `THIRD_PARTY_LICENSES.txt` documenting 0% copyleft, Python standard library runtime, vendored MIT skills, dev tooling, and 10 runtime invariants.
  - Added `THIRD_PARTY_LICENSES.txt` to PEP 621 `license-files` in `pyproject.toml` and updated `Homepage` to canonical URL `https://github.com/ellmos-ai/skills#readme`.
  - Saturated `pyproject.toml` keywords to 20/20 matching the 20 GitHub remote repository topics.
  - Section 18 / `SECURITY.md`: Integrated binding 48-Hour Response SLA & 5-Day Triage commitment and German statutory notice under § 521 BGB (Gefälligkeitsrecht) in both English and German.
  - Synchronized `llms.txt` with `Last-checked: 2026-09-29`, 452 passing tests, and Level 1 SBOM companion reference.

## 2026-09-24

- **Scope Skills宝 link to Chinese with a lang-only marker (follow-up)**:
  Per user feedback, Skills宝 (skilery.com) is only relevant to Chinese users and should not
  have been translated into all six language files (see the entry directly below). Removed
  the translated copies from `README_de.md`/`README_es.md`/`README_ja.md`/`README_ru.md` and
  wrapped the sentence in `README.md`/`README_zh.md` with a new, invisible
  `<!-- lang-only: zh --> ... <!-- /lang-only -->` HTML-comment marker (no established single
  standard exists for this narrow case). The `bilingual-doc-sync` skill's parity tooling
  recognizes and respects this marker — see that skill's own changelog for details.
- **Restore Skills宝 discovery link**: The community-contributed
  line "Chinese users can also search and install skills through [Skills宝](https://skilery.com)"
  (PR #1, merged as `db3a117` on 2026-04-30) was lost during a full git history rewrite of
  this repository — `db3a117` shares no common ancestor with current `master` (both lines
  have an identically-timestamped but differently-hashed "Initial structure" root commit,
  the classic signature of a history-rewriting tool preserving author dates). No single
  removing commit exists; the rewritten history simply never carried this line forward.
  Restored the sentence, translated, in all six maintained language files
  (`README.md`, `README_de.md`, `README_zh.md`, `README_es.md`, `README_ja.md`,
  `README_ru.md`).
- **Repository discoverability, architecture diagrams & notice attribution (Pfad B)**:
  - Version freeze maintained strictly at `1.4.4` (no version bumping during Pfad A/B maintenance).
  - Synchronized `System Architecture` flowchart in `README.md` and `README_de.md` with exact live metrics: updated public catalog count to 142 (380 tracked), corrected domain counts across all 11 categories (`dev (25)`, `infrastructure (32)`, `utilities (29)`), and updated Pytest suite node to 305 passing tests (186 subtests).
  - Anchored all 16 Quick Navigation sections in `README.md` and `README_de.md` with explicit `<a id="..."></a>` HTML anchor tags ensuring robust navigation parity across markdown viewers.
  - Added root `NOTICE` file establishing formal open-source copyright notices and attribution for Lukas Geiger, `ellmos-ai`, and `open-bricks` under the MIT License.
  - Updated PEP 621 packaging metadata in `pyproject.toml` to `license-files = ["LICENSE", "NOTICE", "THIRD_PARTY_LICENSES.md"]` and registered `Notice` URL in `[project.urls]`.
  - Saturated GitHub remote repository topics to the maximum 20/20 limit by adding `zero-egress` and expanded packaging keywords with `zero-egress`, `portable-skills`, `agentic-workflows`, `multi-agent`, and `playbooks`.
  - Re-audited `THIRD_PARTY_LICENSES.md` for Pfad B governance (100% Python standard library runtime, 0% copyleft, 10 invariants `INV-LOCAL-01` to `INV-SLA-10`).
  - Synchronized `llms.txt` with `Last-checked: 2026-09-24`, 142 public skills across 11 categories, and updated documentation badges.
  - Expanded automated contract test suite in `testing/test_metadata.py` verifying `NOTICE` integrity, PEP 621 license files array including `NOTICE`, `Notice` project URL, Mermaid architecture node counts, and updated `llms.txt` check date.

## 2026-09-20

- **Technical hygiene, version 1.4.4 & CI matrix hardening (Pfad A)**:
  - Bumped package version to `1.4.4` in `pyproject.toml`.
  - Added PEP 621 `license-files = ["LICENSE", "THIRD_PARTY_LICENSES.md"]` and hardened pytest configuration (`minversion = "7.0"`, `norecursedirs`).
  - Added `timeout-minutes: 15` runaway guardrails to the test matrix workflow (`.github/workflows/tests.yml`).
  - Hardened `.github/workflows/skill-validation.yml` with `timeout-minutes: 10` and concurrency cancel-in-progress.
  - Standardized `.github/workflows/stale.yml`, `.github/workflows/welcome.yml`, and `.github/workflows/auto-assign.yml` with explicit job timeouts and concurrency control.
  - Hardened `.gitignore` against multi-host cloud-sync conflict copies (`*conflicted copy*`, `* (Kopie)*`, `* (Copy)*`, host-tagged conflict artifacts), canonical multi-agent lock patterns (`LOCK.user.*`, `LOCK.until.*`, `LOCK.condition.*`, `.automation-lock`, preserving `!package-lock.json`), and test caches (`.hypothesis/`, `.turbo/`, `.nyc_output/`, `.tox/`, `.mypy_cache/`, `*.orig`).
  - Re-audited `THIRD_PARTY_LICENSES.md` for release `1.4.4` (100% Python standard library runtime, 0% copyleft, verified 10 invariants `INV-LOCAL-01` to `INV-SLA-10`).
  - Fixed ruff F541 static linting issue in `testing/test_metadata.py`.
  - Expanded automated contract test suite in `testing/test_metadata.py` verifying CI job timeouts, multi-host gitignore defenses, PEP 621 license files, and license audit recency.
  - Synchronized version `1.4.4`, `Last-checked: 2026-09-20`, and documentation badges across `README.md`, `README_de.md`, and `llms.txt`.

## 2026-09-13

- **Marketing, discoverability, target personas & comparative matrix (Pfad B)**:
  - Bumped package version to `1.4.3` in `pyproject.toml`.
  - Added dedicated `THIRD_PARTY_LICENSES.md` inventory documenting runtime, build, and test dependencies with 100% permissive licenses (MIT, PSF 2.0, Apache-2.0), 0% copyleft, zero cloud telemetry, unprivileged user-mode non-elevation, and 10 Governance and Runtime Invariants (`INV-LOCAL-01` to `INV-SLA-10`).
  - Added repository-level `MARKETING-LOG.txt` establishing 4 target personas, bilingual high-intent keyword matrix (EN/DE), 10-dimension comparative matrix vs 4 alternatives, and governance invariants.
  - Aligned bilingual README architecture (`README.md` and `README_de.md`) with 16-point quick navigation bar, 100% mutual anchor parity (`#target-personas--discoverability` / `#zielgruppen--auffindbarkeit`, `#comparative-matrix-vs-alternatives` / `#vergleichsmatrix-gegenueber-alternativen`, `#third-party-licenses--transparency` / `#drittanbieter-lizenzen--transparenz`), and Shields.io badges.
  - Added project URLs in `pyproject.toml` for `Third-Party Licenses`, `Marketing Log`, and `LLM Context`.
  - Synchronized `SECURITY.md` supported release lines (`1.4.x`) and linked third-party invariant governance.
  - Synchronized `llms.txt` with version `1.4.3`, `Last-checked: 2026-09-13`, and updated passing pytest counts.
  - Expanded automated contract test suite in `testing/test_metadata.py` with tests verifying personas, comparative matrix, third-party licenses, marketing log, and mutual anchor parity.

## 2026-09-11

- **Technical hygiene, version 1.4.2 & CI standardization**:
  - Bumped package version to `1.4.2` in `pyproject.toml`.
  - Added PEP 621 metadata URLs (`Parent Organization`, `Umbrella Ecosystem`) and standardized pytest `addopts = "-ra -v"`.
  - Hardened `.gitignore` against multi-host sync conflict artifacts, lock files, and test coverage caches (`*-conflict-*`, `*.sync-conflict-*`, host-scoped sync patterns, `LOCK`, `uv.lock`, `.coverage.*`).
  - Added concurrency controls (`cancel-in-progress: true`), bytecode pre-compilation gate (`python -m compileall`), and standardized pytest options (`-ra -v`) to CI workflow `.github/workflows/tests.yml`.
  - Updated `SECURITY.md` supported release lines to `1.4.x`.
  - Synchronized Pytest test counts (278 passed, 186 subtests) and Public Skills badge (138 catalog components) across `README.md`, `README_de.md`, and `llms.txt`.
  - Added contract tests in `testing/test_metadata.py` verifying extended hygiene, PEP 621 URLs, CI concurrency, and documentation parity.

## 2026-08-26

- **Gitless privacy-gate delegation**: removed the host-specific canonical
  checkout default from `testing/privacy_gate.py`. Gitless archives and
  enriched projections now fail closed unless the operator supplies an exact
  Git worktree root with `--canonical-repo`; delegation runs that checkout's
  current gate and preserves its exit status and output. Regression tests cover
  missing, invalid, and valid explicit checkout paths.

## 2026-08-24

- **`folder-organization` 1.1.0**: adds a standalone, provider- and user-neutral
  protocol for explainable semantic folder organization, version and log
  review, reversible trash proposals, and Cut-and-Clue consolidation with a
  byte-identical evidence copy. The bundled standard-library inventory helper
  is source-read-only, never overwrites output, treats log/version matches only
  as low-confidence review leads, and uses integrations such as FolderHome,
  FileCommander, doc-services, Gardeners, or recurring-rule automation only as
  optional capability seeds. A portable exporter normalizes the library
  frontmatter to the common `name`/`description` baseline. A configurable
  secrets policy keeps protected names such as `.env` out of semantic reads,
  redacts incidental signal matches, and plans approved cloud localization to
  a restrictive local root with opaque mapping and non-secret pointers.

- **`skill-explorer` 1.1.1**: accepts legacy JSON or Python-repr dependency
  metadata, normalizes scalar entries, degrades malformed optional metadata to
  an empty dependency set, and uses an ASCII console arrow for Windows codepage
  compatibility. Focused regression tests cover all three dependency cases.

- **`skills/third-party/grill-me` + `skills/third-party/grilling`**: first
  occupants of the third-party areal. Vendored from `mattpocock/skills`
  (MIT, upstream `https://github.com/mattpocock/skills`) because a user asked whether a "grill me" skill (adversarial
  interrogation of a still-open plan/idea, distinct from this library's
  artifact-review skills such as `code-review`/`3agenten-review`/
  `7phasen-review`/`caveman-review`) already existed; none did, and this
  upstream implementation (design-tree / frontier / rounds interrogation
  method) is the well-known MIT-licensed original the term refers to, so it
  was adopted rather than re-implemented. `grill-me` is the thin,
  explicit-only entry point (`disable-model-invocation: true`); `grilling`
  carries the actual mechanism and can also be reached directly. Both carry
  the mandatory upstream `LICENSE` file next to `SKILL.md`. Modification vs.
  upstream (documented inline in each file): `description` extended with
  German trigger phrases ("grill mich"); `category`/`language` recommended
  fields added for local registry integration. Also deployed to
  `~/.claude/skills/grill-me/` and `~/.claude/skills/grilling/`.

- **`orchestrator` 1.2.0 -> 1.3.0**: adds `operating_mode`/`mode_label` per
  profile (explicit names for the three user-specified operating modes —
  "work alone" / "small delegations" / "pure orchestrator") and
  `teammate_model_whitelist` per profile (empty = unrestricted; reuses the
  existing `config.json.overrides` mechanism, no new config surface).
  Documents phase-/task-flexible mid-session profile switching and token
  efficiency as the primary criterion when `default_worker_model` is unset.
  Cross-references the new `sparmodus`/`notaus` skills and the
  `token_budget.json` statusline bridge as an additional `report_path`
  source. No change to the documented zero-config default. Delta build (builds on the base resource-profile mechanism in 1.2.0).

## 2026-08-23

- **`visibility` is now a declared, enforced field (breaking)**: every canonical
  `SKILL.md` must carry `visibility`. A missing field is read as private
  (`private-only`), not as public — the same fail-closed default already used
  elsewhere. Translation variants keep inheriting from their canonical sibling,
  so only an *explicit* private declaration demotes them.
- **Listing and `.gitignore` must now agree**: a new consistency gate compares
  the declared visibility of every skill against what git actually tracks.
  Public-but-untracked and tracked-but-private both fail the gate, so the two
  switches can no longer disagree silently.
- **`skills/third-party/` areal for foreign skills**: foreign material lives in
  its own areal under a reduced five-field contract (`name`, `description`,
  `third_party`, `license`, `upstream`) instead of the full nine, with SPDX
  form-checking and an allow-list of redistributable licences. A foreign skill
  without a resolvable licence cannot enter the areal. `skills/_reference/` is
  gitignored and holds material we only use, never redistribute.
- **Two new optional frontmatter fields**: `third_party` and `license` may be
  set on any skill; they carry no parser consequence unless the skill sits in
  the third-party areal, where both become mandatory.
- **Windows placeholder gap closed in the privacy gate**: `user` and `username`
  were treated as generic home-directory placeholders, which made the scanner
  blind to real paths on a Windows account literally named `User`. Windows and
  POSIX allow-lists are now separate; the sharper gate immediately surfaced two
  further concrete paths, one of them JSON-escaped.
- **Tests**: eleven negative tests for the third-party gate (including two for
  the collision between the visibility gate and the areal's reduced contract,
  where a foreign skill would otherwise have been tracked *and* private).

## 2026-08-22

- **`agents-bridge` 3.0.1 Windows portability fix**: normalized both sides of
  bounded path comparisons so temporary-directory short-name aliases remain
  portable across the Windows CI matrix.
- **`agents-bridge` 3.0.0 portable instance contract**: added explicit
  single-primary authority, provider/truth pointer graphs, privacy-gated capture,
  previewed and reversible restore, projection drift detection, separate memory
  silos, file messaging with ACK/receipts, presence, and cooperative lease locks.
  Added bilingual contracts and migration guides, JSON Schema, synthetic
  cross-provider fixtures, privacy negatives, and idempotence/rollback tests.

## 2026-08-21

- **Technical Hygiene, CI Matrix Hardening & Security Parity Check (Pfad A)**:
  - Added bilingual `SECURITY.md` (English & German) with explicit Zero-Egress, Local-First, Non-Elevation (User-Mode execution), and Privacy Gate boundary guarantees alongside responsible disclosure channels (`security@ellmos.ai` / `support@lukasgeiger.com`) and GitHub Security Advisories.
  - Implemented multi-OS matrix (`ubuntu-latest`, `windows-latest`, `macos-latest`) and Python matrix `["3.10", "3.11", "3.12", "3.13"]` GitHub Actions CI workflow in `.github/workflows/tests.yml` with pip caching, ruff linting, pytest test suite, and privacy gate validation.
  - Hardened `pyproject.toml` with PEP 621 classifiers for Python 3.13, OS Independent, Microsoft Windows, POSIX Linux, MacOS, and comprehensive `[project.urls]` entries (Homepage, Documentation, Repository, Bug Tracker, Changelog, Security).
  - Extended automated contract test suite in `testing/test_metadata.py` with 7 dedicated test cases verifying security policy integrity, multi-OS CI matrix contracts, PEP 621 metadata, `llms.txt` synchronization, and bilingual README parity.
  - Integrated interactive bilingual Mermaid sequence diagrams for Multi-Agent Skill Discovery, Boundary Verification & Dynamic Ingestion Lifecycle in both `README.md` and `README_de.md`.
  - Synchronized Shields.io badges across READMEs (CI Tests badge, Pytest 131 passed / 184 subtests, Python >=3.10 | 3.13, Zero-Egress Privacy, Local-First Security).
  - Synchronized `llms.txt` Last-checked timestamp to `2026-08-21` and linked `SECURITY.md`.
  - Verified full test suite 100% green (131 passed, 184 subtests passed in pytest; ruff check 100% clean; privacy gate clean).

## 2026-08-20

- **Gitless public-source contract**: added a Git-generated, versioned
  `registry/public-skill-files.json` authority for public skill and language
  artifacts. Registry checks now fail closed on stale, unsafe, or missing
  manifested files while enriched Plan-D projections ignore unmanifested
  internal extras without deleting them.
- **Public skill host-neutrality gate**: removed machine names, concrete local checkout paths,
  installation snapshots and private ticket references from the Paveman wrapper; added a
  privacy regression for host-scoped development roots and neutralized the three same-class
  path examples it exposed in `tidy-up`, `hackathon-operator`, and
  `file-collect-sort-action`.
- **P-006 public-registry language discovery**: extended the deterministic catalog from
  the six Full-Set codes to the complete canonical order DE, EN, ES, ZH, JA, RU, FR,
  HI, AR, BN, PT. Existing flat and legacy World variants are now discoverable,
  unsupported language suffixes fail closed, and the regenerated public registry
  exposes all 96 tracked French skill variants without changing component paths,
  counts, descriptions, or privacy fields.
- **`work-autonomous` bilingual contract repair**: synchronized the English skill with the
  already released German 1.3.0 `tidy-up` integration and added a regression test for shared
  version/date, heading/fence counts, and the cross-skill reference. Runtime deployment drift is
  handled separately from the public source.
- **New skill: `choose-your-orchestrator`** (`skills/infrastructure/choose-your-orchestrator/`, 1.0.0):
  adds a short recommendation dialogue and a compact session contract for selecting
  existing orchestration, swarm, model-routing, optional preference-model, budget,
  spawn-depth, write-boundary, evidence, escalation, and authority constraints before
  complex multi-agent work. German and English core versions are structurally aligned;
  static quality score: 5.0/5.
- **`skill-finder` 0.7.0**: routes uncertain or not-yet-bounded multi-agent work through
  `choose-your-orchestrator` before execution with `orchestrator`, `swarm-operations`,
  or `model-strategy`.

## 2026-08-18

- **New skill: `file-collect-sort-action`** (`skills/utilities/file-collect-sort-action/`, 1.0.0):
  routes trigger phrases like "collect all X from folder Y into Z" / "sort this folder
  automatically" to the `file-collect-sort-action` (fcsa) module — a config-driven scan →
  categorize → act agent with mandatory dry-run-first safety gating. Quality score 5.0/5.
- **`skill-finder` 0.3.0** (`skills/infrastructure/skill-finder/`): routing row added for
  `file-collect-sort-action`; also restored a `reissverschluss-merge` routing row and a
  `version:` field that only existed in the deployed copy (`~/.claude/skills/`) but not in
  this repo's source — closing the same source-vs-deployment drift pattern found and fixed
  elsewhere.

## 2026-08-17

- **orchestrator skill 1.2.0** (`skills/infrastructure/orchestrator/`):
  - Added optional resource-profile layer: `profiles.json` (named profiles `solo`/`spar`/`burst`) and `config.json` (active profile, overrides, session override) alongside `SKILL.md`.
  - Added optional token-credit-driven auto profile switching (`config.json.token_tracker`) that recycles an existing tracker instead of building a new one — read-only, no process spawn, two-threshold hysteresis, fail-closed on unreadable state.
  - Neutrality preserved: without both files the skill behaves exactly as before (documented spar-profile default); the canonical `config.json` ships with the tracker disabled and no host paths — real paths belong only in each user's local copy.
  - `registry/components.json` version bumped to `1.2.0`.

## 2026-08-16

- **Discoverability, README-Design, Badges & Metadata Parity Check (Pfad B)**:
  - Standardized project packaging with PEP 621 compliant `pyproject.toml` (`[project]`, `[tool.pytest.ini_options]`, `[tool.ruff]`).
  - Added automated metadata, manifest, and component parity test suite (`testing/test_metadata.py`) verifying schema v1 integrity, component existence, `llms.txt` synchronization, and multilingual README consistency.
  - Synchronized Shields.io badges in `README.md` and `README_de.md` (Pytest: 100 passed, Python >=3.10, `ellmos-ai` ecosystem, `open-bricks` umbrella, 132 public catalog components / 376 tracked skills, `llms.txt`).
  - Integrated interactive bilingual Mermaid System Architecture and execution fabric diagrams in both English and German READMEs.
  - Linked sibling tools and ecosystem matrix (`BACH`, `ellmos-controlcenter-mcp`, `system-explorer`, `workflowhooker`, `sqlite-transit-sync`, `DevCenter`, `CodeBox`).
  - Updated `llms.txt` with latest 2026-08-16 timestamp, 100 passing tests, and updated category breakdown.
  - Rebuilt public catalog index `registry/components.json` with 132 public skills.
  - Verified full test suite 100% green (100 passed, 180 subtests passed in pytest; ruff check 100% clean).

## 2026-08-06

- **New skill: `piggyback-hosting`** (`skills/dev/piggyback-hosting/`): migrated from the standalone `lukisch/huckepack` repository. Hosting pattern for making a locally-built application safely hostable without building user management (host stores nothing, visitor's browser stores everything). Ships `references/DATA-FLOW-TEMPLATE.md`, `references/PRIVACY-TEMPLATE.md` and `references/RECHT.md` (German first-look legal assessment, GDPR/TDDDG/UWG). Rebuilt `registry/components.json` and `SKILLS-MAP.md` (116 components).

## 2026-08-03

- **Technical Hygiene & Maintenance Check (Pfad A)**: Synchronized `llms.txt` timestamp to 2026-08-03 and test assertion count (86 passed).
- **Public Registry & Test Suite Refinement**: Updated `build_public_registry.py` and `testing/test_public_registry.py` to filter out archived directories (`_archive`) and non-public visibility skills (`private-only`). Rebuilt `registry/components.json` and `SKILLS-MAP.md`. Verified test suite 100% green (86/86 passed).
- **Documentation Badges**: Added `Pytest: 86 passed`, `ellmos-ai` ecosystem, and `open-bricks` umbrella Shields.io badges to `README.md` and `README_de.md`.

## 2026-07-30

- Restored the public/private boundary after an early publication: neutral
  public method cores remain in this repository, while personal profiles,
  Store-operator workflows, app-specific adapters, databases, local paths, and
  personal defaults live in a separate private No-Push repository.
- Split the education workflow explicitly: `foerderplaner` handles teaching and
  support planning, the separate public `report-forge` project handles general
  report generation, and personal support-report templates remain private.
- Added a CI privacy gate for concrete user-home paths, known private hosts,
  token patterns, and accidentally tracked ignored files.
- Removed 19 imported HyperFrames skills from the public catalog. They are not
  Ellmos-authored and are retained only in a private vendor area with their
  actual HeyGen/HyperFrames provenance and Apache-2.0 license.
- Replaced the internal 142-component registry with a minimal public
  120-component discovery index. Ownership assessments, privacy
  classifications, branch data, warnings, and the full maintainer registry
  remain private.
- Rebuilt `SKILLS-MAP.md`, all six root README language versions and `llms.txt`
  from the 120 skills that are actually public.
- Added genuine German translations for the six infrastructure skills whose
  former `SKILL.de.md` files incorrectly contained English.
- Embedded existing skill banners consistently in the matching `SKILL*.md`
  language files. Skills without a banner asset remain unchanged.
- Rewrote the public `master` history to remove prematurely published private
  workflows, third-party skill copies, translation scratch scripts, and
  concrete local user/host markers.
- **Education Category Deep Multilingual Expansion**: Completed 100% deep, localized sentence-by-sentence multi-language translation (DE, EN, ES, FR, JA, ZH, RU) across all 5 skills in `skills/education/` (`academic-study-control`, `academic-study-learn`, `academic-study-test`, `foerderplaner`, `worksheet-generator`).
- **Metacognitive Skill & Injector Enhancements**: Integrated Baddeley's Working Memory (State + Hooks), Miyake's Central Executive functions (Inhibition, Shifting, Updating), CBT Cognitive Restructuring, ACT Defusion, Pre-Flight Goal Checklists, and Mandatory External Provider Sign-off into `skills/infrastructure/metacognitive-injectors` and `agy_metacognitive_prompt_injector.py`.

## 2026-07-28


- Refreshed the public catalog surfaces to 83 tracked skills / 108 definitions
  and regenerated the 83-component registry, including the two previously
  omitted After-Care skills.
- Extended the privacy gate for local catalog-analysis output and the
  host-specific `sync-procedure` skill so neither can enter the public repo
  accidentally.
- Added `automation-self-care` 1.0.0: provider-neutral discovery, planning and
  staged installation of a self-maintaining scheduler core set derived from the
  original ANTIGRAVITY maintenance family and its later F1-F6 adaptations.
- Added `semantic-persona-routing` 1.0.0: portable coordinator-role, expert,
  persona and live-skill routing maps with exact provenance resolution,
  conservative candidates and visible endpoint gaps.
- Updated catalog documentation to 82 tracked skills / 107 definitions and
  verified the complete suite with 52 passing tests.

## 2026-07-27

- `agent-config-sync` 0.3.0: provider/app-class discovery, topology offers and
  user-selected single or multi-file truth.
- `mcp-config-sync` 2.0.0: provider-neutral MCP entry point; the former Claude
  pair is now an explicit legacy profile.
- `agents-bridge` 2.0.0: removed the implicit personal CLAUDE.md/OneDrive truth,
  added neutral boot-surface discovery, ordered user-selected truth profiles
  and a read-only loader renderer.
- Refreshed public catalog counts to 80 tracked skills / 105 definitions and
  the verified test badge to 46 passing pytest tests.

## Unreleased

### Added (2026-07-29)

- `letter-hooker` 1.0.0: Extension of `automation-self-care` for prompt-level preflight bootloaders, document traversal, and self-healing context enrichment for systems without native JSON event-hooks (e.g. Antigravity / Gemini CLI).
- `staircase-routing` 1.0.0: Isolated navigation and routing strategy for searching upward and downward for signpost documents (`CLAUDE.md`, `AGENTS.md`, `README.md`) and user-configurable buzzwords.
- `wayfinding-routing` 1.0.0: Universal LLM navigation, self-orientation, and emergency recovery skill. Integrates synonym strategies: `survival-routing`, `dead-reckoning`, `pathfinder-routing`, and `celestial-routing`.
- **Stage 2 Translation Expansion**: Completed 1:1 German & English bilingual coverage across 100% of skills (116/116 skills at Stage 2).
- **Stage 3 Multilingual Expansion**: Elevated 100% of skills across the entire library to Stage 3 Multilingualism by adding Spanish translations (`SKILL.es.md`).
- **Full Stage 3+ Multi-Language Expansion**: Completed full 7-language coverage across 100% of skills (116/116 skills now available in DE, EN, ES, FR, JA, ZH, RU).

### Maintenance & Discoverability (2026-07-27)

- Updated `llms.txt` header (`Last-checked: 2026-07-27`) and documented test suite verification (56 passing test suite assertions, 100% green).
- Added Shields.io test suite badges (56 passed tests) to `README.md` and `README_de.md`.
- `catalog.py`: Normalized `fm["_path"]` using `.as_posix()` so that relative skill directory paths on Windows do not produce backslashes (`\`), preventing malformed category names in catalog listings.

### Maintenance & Discoverability (2026-07-26)

- Synchronized catalog metadata and README tracked skill counts (79 tracked runtime skills in 10 categories, 104 total catalog definitions).
- Updated `llms.txt` header (`Last-checked: 2026-07-26`), dev category skill count (15), and agent search context.
- Added visual Shields.io badges (Python 3.10+, 79 Tracked Skills, LLM-Ready llms.txt, Catalog Quality 4.8/5) to `README.md` and `README_de.md`.
- Added GFM `[!NOTE]` callout box for AI Agent & LLM Integration in both English and German landing pages.
- Added Mermaid System Architecture diagram visualizing `catalog.py` -> 10 Categories -> `SKILL.md` -> LLM Runtimes.

### Added (2026-07-23)

- 12 skills published after a full publication audit of the private skill pool
  (privacy-checked, user-neutralized, both validation gates green):
  - New category `assist` (9): `dev`, `dossier-briefing`, `kalender`,
    `location-suche`, `medizin-daten`, `reiseroute`, `tageszeitung`,
    `transkription`, `wetter` — key-free personal-assistant skills built on
    free/open endpoints (wttr.in, OSM/Nominatim/OSRM) or local SQLite stores.
  - New category `production` (1): `textproduction` — text-production router
    with a local LaTeX press-release compiler.
  - `game-dev/using-blender` — general Blender workflow for AI agents.
  - `utilities/privat-mail-writer` — privacy-by-design private-mail drafting
    with lazy, data-sparing per-contact style profiles.
  - Catalog grows 64 -> 76 tracked runtime skills; registry, README catalog
    tables, `SKILLS-MAP.md`, and `llms.txt` updated accordingly.
- `utilities/bewerbungsexperte` published after explicit owner decision
  (end-to-end job-application support with a database/folder-driven ASCII CV
  generator, standalone since v1.1) — catalog now 77.
- README (EN/DE): six additions to Featured Skills (`research-agent`,
  `agent-config-sync`, `dev-soft-agent`, `llm-text-hygiene`, `idea-mining`,
  and the 19-skill `therapy/` collection) based on a quality re-rating of the
  whole public catalog.
- README (EN/DE): monochrome 16px SVG icons for every category row and every
  Featured Skills entry (`assets/icons/`, 31 icons, neutral gray so they work
  in both GitHub themes).
- Banner rollout started: every skill will gradually receive its own banner
  (`banner.png`, 1200x300, embedded after the frontmatter in `SKILL.md`; design
  family matches the repository banner). First wave: all 20 featured skills
  plus a collection banner for `skills/therapy/`. New "Banner" section in
  `docs/CONVENTIONS.md`.

### Fixed (2026-07-23)

- `testing/skill_tester.py`: stdlib classification — `wave`, `__future__`,
  `ast`, `queue`, `zipfile`, `tarfile`, `gzip`, `pickle`, `array` are no longer
  miscounted as external pip dependencies in S003.

- `registry/components.json` regenerated (61 → 64 components): the three pointer
  skills `law-checker`, `steuer-assistent`, and `worksheet-generator` were tracked
  but missing from the catalog index. `llms.txt` skill count updated accordingly
  (61 → 64). All 64 skills validate against their type-matched schemas.

### Fixed (2026-07-13)

- `llms.txt`: Skill-Gesamtzahl korrigiert (66 → 61 getrackte Runtime-Skills, entsprach
  bereits `README.md`/`README_de.md`). Wird künftig über ein internes `readme-sync`-Tool
  gegen den git-getrackten Bestand geprüft, um erneute Zähl-Drift zu vermeiden.

- `utilities/video-transcriber`: YouTube-URL-Erkennung prüft jetzt exakte
  Hostnamen oder vertrauenswürdige Subdomains statt freier Suffix-Treffer.
### Added (2026-06-20)

- New public skill `game-dev/using-blender` 1.0.0 (user-agnostic Blender workflow routing across GUI, headless `bpy`, export/reimport validation, and reviewed MCP options; DE). Catalog counts updated to 66 public skills (game-dev 5) in `README.md`, `README_de.md`, and `llms.txt`.
- New private skill `game-dev/build-assets-with-blender` 1.0.0 for the local Roblox/game-asset pipeline; it is intentionally listed in `.gitignore` and not part of the public catalog.

### Changed (2026-06-20)

- Renamed `utilities/yt-transcriber` → `utilities/video-transcriber` (v1.1.0): YouTube branding
  policy prohibits „yt" as an abbreviation in product/tool names; script renamed from
  `yt_transcriber.py` to `video_transcriber.py`; usage disclaimer and dependency licenses
  (MIT / Unlicense) added; YouTube referenced descriptively only. Backward-compat wrapper
  `skills/utilities/yt-transcriber/yt_transcriber.py` retained for old references.
  Root `README.md` entry updated; `SKILL.md` + `SKILL.en.md` debrand to `video-transcriber`.

### Added (2026-06-20) — Versionierungs-Kern (Etappen 5, 6, 8)

- `versionctl.py` 1.0.0 (Etappe 5): Neues CLI mit vier Befehlen: `status` (Drift skills/ vs. Registry), `validate` (Skills gegen skill-v1-Schema + CONVENTIONS prüfen), `inventory` (reproduzierbarer Inventory-Report ohne absolute Pfade), `registry-generate` (produktive Registry aus realem Skill-Bestand erzeugen). Stdlib-only, kein externer JSON-Schema-Validator, eigener Inline-Validator mit allOf/$ref-Unterstützung. 22 pytest-Tests in `testing/test_versionctl.py` (tmp_path-Fixtures, keine echten Dateisystem-Zugriffe).
  - Note (2026-09-03): this tool was removed from this public repository on 2026-06-21 as part of an internal-tooling cleanup. It now lives in a private, unpublished companion repository and is not distributed with this repository or included in any release of it.
- `registry/components.json` + `registry/forks.json` + `registry/branches.json` + `registry/releases.json` + `registry/deployments.json` (Etappe 8): Produktive Registry, auto-generiert aus 52 öffentlichen Skills via `versionctl registry-generate`. Gitignorierte private Skills werden durch `git ls-files`-Filter automatisch ausgeschlossen. Schema-valide, reproduzierbar, privatsicher (kein absoluter Systempfad).
- `templates/SKILL.md`, `templates/PROMPT.md`, `templates/WORKFLOW.md`, `templates/AGENT.md` (Etappe 6): Neue Komponenten-Templates mit vollständigem Frontmatter (Pflichtfelder + Provenance-Block gemäß CONVENTIONS.md und Konzept). Additiv — keine bestehenden Skills geändert.
- `testing/test_versionctl.py`: 22 Tests für versionctl (Schema-Validation positiv+negativ, Registry-Generierung, Reproduzierbarkeit, Drift-Erkennung, Inventory-Privatsicherheit, Pfad-Leak-Check).
  - Note (2026-09-03): removed from this public repository on 2026-06-21 along with `versionctl.py` (internal-tooling cleanup); not distributed here.

### Added (2026-06-20)

- New skill `education/academic-study-control` 1.0.0 (institution-neutral semester and deadline management: source-checked planning, optional calendar and mail integration, privacy-first data handling; fully generic placeholders for institution, LMS, module prefix, and status files; DE).
- New skill `education/academic-study-learn` 1.0.0 (source-based learning workflow: five-phase cycle of goal-setting, core-idea extraction, glossary, transfer, and retrieval practice; works with any field of study and material type; DE).
- New skill `education/academic-study-test` 1.0.0 (exam and test preparation: five modes — quick test, exam block, oral exam, assignment training, error diagnosis — with a five-criterion scoring rubric and strict ethics boundary against supporting live exams; DE).
- Catalog counts updated to 65 skills (education +3) in `README.md`, `README_de.md`, and `llms.txt`. `education` category added to public catalog in all three files.

### Added (2026-06-18)

- New skill `dev/github-repo-care` 1.0.0 (safe GitHub repository creation and maintenance workflow: local rules, locks, `.gitignore`, privacy gate, README/i18n/banner/metadata, release tag, GitHub release, CI verification, organization profile links, `llms.txt`, and registry updates; DE+EN). Catalog counts updated to 45 skills (dev 11) in `README.md`, `README_de.md`, and `llms.txt`.

### Added (2026-06-13)

- New skill `utilities/decision-briefing` 1.0.0 (work through many open decisions on one topic: capture and inventory, numbered briefing with A/B/C/D options and a marked recommendation, letter/batch answers like "1A 2C 3B", results table and write-back into source documents; ported from the BACH expert `decision-briefing`, scanner component deliberately removed; DE+EN). Catalog counts updated to 44 skills (utilities 11) in `README.md`, `README_de.md`, and `llms.txt`.
- New skill `utilities/structured-thinking` 1.0.0 (meta-skill combining think, brainstorm, and decide into a 3-phase workflow: analyze, ideate, decide; DE+EN). Catalog counts updated to 43 skills (utilities 10) in `README.md`, `README_de.md`, and `llms.txt`.
- New tool `skill_sync.py`: deploy/drift CLI between the repo (source of truth, `skills/<category>/<name>/`) and the local deployment (`~/.claude/skills/<name>/`, flat). Commands: `status` (drift report), `deploy [skill ...] [--dry-run]`, `diff <skill>`. Understands the local deregistration pattern (`SKILL.md` deployed as `CONTENT.md`) and a hold list (`.sync-hold`) for deliberate local forks; never deletes target-only skills. Tests in `testing/test_skill_sync.py` (24 cases, tmp-path fixtures).
  - Note (2026-09-03): this tool was removed from this public repository on 2026-06-21 as part of an internal-tooling cleanup. It now lives in a private, unpublished companion repository and is not distributed with this repository or included in any release of it.
- `dev/bugsweep` 1.1.0: backported the model rule for final review (newer model classes self-verify via tests + a real smoke run; no external review needed) from the local installation, DE+EN.
- New skill `dev/bugsweep` (systematic bug sweep with codebase-scaled target, doubling escalation, area tracking; published with full frontmatter, DE+EN).
- New skill `dev/pipeline-optimizer` 1.2.0 (6-step renovation procedure for pipelines and project folders; published with generic example structures instead of personal pipeline names, DE+EN, incl. `references/optimal-project-structure.md`).
- New skill `infrastructure/mcp-config-sync` 1.0.1 (MCP server sync between Claude Code and Claude Desktop; scripts and template use `%USERPROFILE%`/`$HOME` placeholders, DE+EN).
- `dev/dev-cycle` 1.1.0: new "phase-specific skills" table linking project-onboarding, docs-analysis, pipeline-optimizer, bugfix-protocol, and bugsweep (DE+EN).
- English versions (`SKILL.en.md`) for `therapy/systemisch-loesungsfokussiert` and `utilities/yt-transcriber`; `dev/model-strategy` English version updated to 2.0.0.
- Catalog counts updated to 42 skills (dev 10, infrastructure 2) in `README.md`, `README_de.md`, and `llms.txt`.

### Added

- New skill `therapy/systemisch-loesungsfokussiert` (SFBT + systemic questioning, merged from `solution-focused-therapy` and `systemic-questioning`).
- New `SKILL.md` for `utilities/yt-transcriber` (was the only published skill without one).
- `model-strategy` 2.0.0: cross-agent delegation (Gemini, Codex, Ollama), advisor pairing, reachability matrix (examples use generic placeholders).
- `catalog.py`: `--language` filter, portable subprocess invocation of `skill_tester.py`.
- Cross-reference ("Siehe auch") sections and content deduplication across 12 therapy and 3 utilities skills.

### Fixed

- `testing/skill_tester.py`: crash (`ValueError`) when invoked with a relative skill path; paths are now resolved before `relative_to`.
- Catalog counts in `README.md`, `README_de.md`, and `llms.txt` updated to 39 skills; removed stale `skills/_examples/` listing (example moved to `skills/web/web-reading/`).

### Added (2026-06-11)

- Added current discovery metadata for LLM crawlers, including `Last-checked: 2026-06-11`, audience notes, and additional `SKILL.md` search phrases.
- Clarified that the repository is a portable skill catalog rather than an MCP server, SaaS marketplace, prompt pack, or private installer.

### Documentation

- `llms.txt`: `## Last-checked: 2026-06-11` als ersten Header gesetzt; `## Search Phrases` als fenced code block standardisiert (war Prosa-Absatz).
