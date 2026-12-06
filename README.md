<img src="assets/banner.png" width="100%" alt="ellmos skills Banner">

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/Language-English-2563eb" alt="English"></a>
  <a href="README_de.md"><img src="https://img.shields.io/badge/Sprache-Deutsch-d97706" alt="Deutsch"></a>
  <a href="README_es.md"><img src="https://img.shields.io/badge/Idioma-Espa%C3%B1ol-dc2626" alt="Español"></a>
  <a href="README_zh.md"><img src="https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-059669" alt="简体中文"></a>
  <a href="README_ja.md"><img src="https://img.shields.io/badge/%E8%A8%80%E8%AA%9E-%E6%97%A5%E6%9C%AC%E8%AA%9E-7c3aed" alt="日本語"></a>
  <a href="README_ru.md"><img src="https://img.shields.io/badge/%D0%AF%D0%B7%D1%8B%D0%BA-%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-0891b2" alt="Русский"></a>
  <a href="README_fr.md"><img src="https://img.shields.io/badge/Langue-Fran%C3%A7ais-0ea5e9" alt="Français"></a>
  <a href="README_hi.md"><img src="https://img.shields.io/badge/%E0%A4%AD%E0%A4%BE%E0%A4%B7%E0%A4%BE-%E0%A4%B9%E0%A4%BF%E0%A4%A8%E0%A5%8D%E0%A4%A6%E0%A5%80-7c3aed" alt="हिन्दी"></a>
  <a href="README_ar.md"><img src="https://img.shields.io/badge/%D8%A7%D9%84%D9%84%D8%BA%D8%A9-%D8%A7%D9%84%D8%B9%D8%B1%D8%A8%D9%8A%D8%A9-059669" alt="العربية"></a>
  <a href="README_bn.md"><img src="https://img.shields.io/badge/%E0%A6%AD%E0%A6%BE%E0%A6%B7%E0%A6%BE-%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE-d97706" alt="বাংলা"></a>
  <a href="README_pt.md"><img src="https://img.shields.io/badge/Idioma-Portugu%C3%AAs-dc2626" alt="Português"></a>
</p>

# ellmos skills

**Eleven-language documentation** · [Machine-readable context](llms.txt) · **🗺️ [Browse the skill library online](https://ellmos-ai.github.io/skills.html)** — read and copy every public skill in the browser

> Portable AI skill library for Claude Code-style `SKILL.md` workflows, Codex-compatible agent setups, BACH, AGY/Gemini, and other local-first LLM agent runtimes.

[![CI: Tests](https://github.com/ellmos-ai/skills/actions/workflows/tests.yml/badge.svg)](https://github.com/ellmos-ai/skills/actions/workflows/tests.yml)
[![Version: 1.4.4](https://img.shields.io/badge/Version-1.4.4-blue.svg)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Pytest: 455 passed](https://img.shields.io/badge/Pytest-455%20passed%20(186%20subtests)-success.svg)](testing/)
[![Python: >=3.10 | 3.13](https://img.shields.io/badge/Python->=3.10%20|%203.13-3776AB.svg?logo=python&logoColor=white)](https://python.org)
[![Privacy: Zero-Egress](https://img.shields.io/badge/Privacy-Zero--Egress-10b981.svg)](SECURITY.md)
[![Security: Local-First](https://img.shields.io/badge/Security-Local--First-blue.svg)](SECURITY.md)
[![Security SLA: 48h](https://img.shields.io/badge/Security%20SLA-48h%20%2F%205d-orange.svg)](SECURITY.md)
[![Third-Party: Audited](https://img.shields.io/badge/Third--Party-Audited-brightgreen.svg)](THIRD_PARTY_LICENSES.md)
[![Organization: ellmos-ai](https://img.shields.io/badge/organization-ellmos--ai-blue.svg)](https://github.com/ellmos-ai)
[![Umbrella: open-bricks](https://img.shields.io/badge/umbrella-open--bricks-blue.svg)](https://github.com/open-bricks)
[![Public Skills: 142 Catalog](https://img.shields.io/badge/Public%20Skills-142%20Catalog-brightgreen.svg)](registry/components.json)
[![Tracked: 380 Skills](https://img.shields.io/badge/Tracked-380%20Skills-4f46e5.svg)](SKILLS-MAP.md)
[![LLM-Ready: llms.txt](https://img.shields.io/badge/LLM--Ready-llms.txt-purple.svg)](llms.txt)
[![Notice: MIT](https://img.shields.io/badge/Notice-Attributed-blue.svg)](NOTICE)
[![Contributing: Guidelines](https://img.shields.io/badge/Contributing-Guidelines-blue.svg)](CONTRIBUTING.md)
[![Last Checked: 2026-10-09](https://img.shields.io/badge/Last%20Checked-2026--10--09-informational.svg)](CHANGELOG.md)

> [!NOTE]
> **AI Agent & LLM Integration:** This repository provides standardized `SKILL.md` files with YAML frontmatter that can be consumed directly by Claude Code, Codex, AGY/Gemini, and custom agent runtimes. See [`llms.txt`](llms.txt) for machine-readable context.

> [!IMPORTANT]
> **Reading a copy?** The canonical, always-current version of this library lives at
> **[github.com/ellmos-ai/skills](https://github.com/ellmos-ai/skills)**.
> Forks and mirrors are **not** updated automatically and may be many commits behind —
> check the source before relying on anything you read here.

---

## Quick Navigation

- [01. System Architecture & Quick Reference](#sec-01)
- [02. Multi-Agent Skill Discovery & Execution Lifecycle](#sec-02)
- [03. Target Personas & Discoverability](#sec-03)
- [04. Comparative Matrix vs Alternatives](#sec-04)
- [05. ASCII Four-View Architectural Topology](#sec-05)
- [06. Start Here & Quickstart Playbook](#sec-06)
- [07. Catalog Snapshot & Domain Distribution](#sec-07)
- [08. Featured Skills & Real-World Workflows](#sec-08)
- [09. Public/Private Boundary & Isolation](#sec-09)
- [10. Education Skills](#sec-10)
- [11. Repository Structure & Directory Layout](#sec-11)
- [12. Skill Metadata & Frontmatter Anatomy](#sec-12)
- [13. Validation & Automated Quality Gates](#sec-13)
- [14. Search Context & High-Intent Indexing](#sec-14)
- [15. Governance & Runtime Invariants Matrix](#sec-15)
- [16. Ecosystem & Sibling Projects](#sec-16)
- [17. Third-Party Licenses, Level 1 SBOM & RunAsInvoker](#sec-17)
- [18. Security Policy, § 521 BGB Statutory Disclaimer & 48h SLA](#sec-18)

---

This repository is the reusable skill catalog of the ellmos ecosystem. It contains standalone process skills, development workflows, research helpers, therapy-oriented methods, infrastructure playbooks, and utility tools in an Anthropic-compatible `SKILL.md` format. Each skill carries its own metadata directly in YAML frontmatter, so runtimes can inspect provenance, compatibility, and dependencies without a central registry.

<a id="sec-01"></a><a id="system-architecture"></a>
## 1. System Architecture & Quick Reference

```mermaid
flowchart TD
    Registry["Public Skill Registry (142 Catalog / 380 Tracked)"] --> Engine["ellmos Skill Runtime & Dispatcher"]
    
    subgraph Catalog ["11 Public Domains"]
        Assist["assist (20)"]
        Dev["dev (25)"]
        Edu["education (5)"]
        Game["game-dev (5)"]
        Infra["infrastructure (32)"]
        Prod["production (1)"]
        Res["research (1)"]
        Therapy["therapy (20)"]
        ThirdParty["third-party (3)"]
        Utils["utilities (29)"]
        Web["web (1)"]
    end
    
    Engine --> Catalog
    Catalog --> Artifacts["SKILL.md Specifications<br/>(YAML Frontmatter + Playbooks + Scripts)"]
    
    subgraph MultiAgentRuntimes ["Multi-Agent Execution Fabric"]
        ClaudeCode["Claude Code (~/.claude/skills)"]
        Codex["Codex (~/.codex/skills)"]
        AGY["Antigravity / Gemini"]
        BACH["BACH Text-OS"]
        LocalOllama["Ollama / Local LLM"]
    end
    
    Artifacts --> MultiAgentRuntimes
    
    subgraph QualityGates ["Quality & Integrity Gates"]
        STests["S-Tests (Static Validation)"]
        LTests["L-Tests (LLM Self-Experience)"]
        UTests["U-Tests (User Experience)"]
        PytestSuite["Pytest Suite (455 Passed / 186 Subtests)"]
    end
    
    Artifacts -.-> QualityGates
```

<a id="sec-02"></a><a id="multi-agent-skill-discovery--execution-lifecycle"></a>
## 2. Multi-Agent Skill Discovery & Execution Lifecycle

```mermaid
sequenceDiagram
    autonumber
    actor Operator as "Agent / Developer"
    participant Dispatcher as "ellmos Skill Engine"
    participant Registry as "Public Catalog"
    participant Gate as "Privacy and Integrity Gate"
    participant Runtime as "Target Agent (Claude, Codex, AGY, BACH)"

    Operator->>Dispatcher: Query skill by domain or task ID (dev/pipeline-optimizer)
    Dispatcher->>Registry: Lookup metadata, schema version and dependencies
    Registry-->>Dispatcher: Return category, frontmatter spec and file path
    Dispatcher->>Gate: Execute privacy and non-elevation boundary check
    Gate-->>Dispatcher: Boundary verified (Zero-Egress and User-Mode clean)
    Dispatcher->>Runtime: Mount SKILL.md and contextual playbooks into agent workspace
    Runtime->>Runtime: Execute structured workflow steps deterministically
    Runtime-->>Operator: Deliver artifact, verification log and status receipt
```

<a id="sec-03"></a><a id="target-personas--discoverability"></a>
## 3. Target Personas & Discoverability

`ellmos-skills` serves four core technical personas across the autonomous agent and platform engineering spectrum:

### `[PERSONA-01]` Autonomous AI Agents & Swarms
- **Profile:** Multi-agent frameworks, orchestrators, and autonomous coding loops (*Claude Code, AGY, Codex, BACH*).
- **Core Pain Point:** Hallucinated workflow steps, fragmented tools, non-deterministic task execution across agent boundaries, and state drift.
- **How `ellmos-skills` Solves It:** Standardized `SKILL.md` format with strict YAML frontmatter, self-contained playbooks, deterministic input/output contracts, and cold-start portability.
- **Key Workflows & Skills:** `infrastructure/agents-bridge`, `dev/pipeline-optimizer`, `utilities/generalizer`, `infrastructure/work-autonomous`.

### `[PERSONA-02]` Enterprise DevOps & Platform Engineers
- **Profile:** Infrastructure architects and platform teams managing developer fleets, scheduled automations, and CI pipelines.
- **Core Pain Point:** Re-inventing operational maintenance, brittle ad-hoc scripts, lack of cross-host parity, and chaotic repository housekeeping.
- **How `ellmos-skills` Solves It:** Ready-to-mount, battle-tested engineering playbooks for refactoring, Git hygiene, and pipeline optimization without vendor tool sprawl.
- **Key Workflows & Skills:** `dev/project-bootstrapper`, `dev/pipeline-bootstrapper`, `utilities/folder-organization`, `dev/github-repo-care`.

### `[PERSONA-03]` Local-First, Privacy & SecOps Specialists
- **Profile:** Security officers, compliance auditors, and privacy engineers in regulated or air-gapped environments.
- **Core Pain Point:** Accidental cloud telemetry leaks, unverified transitive packages, supply-chain vulnerabilities, and elevated execution privileges in agent tools.
- **How `ellmos-skills` Solves It:** Strict Zero-Egress (`INV-LOCAL-01`), automated static privacy boundary gates (`testing/privacy_gate.py`), user-mode execution (`RunAsInvoker`), 0% copyleft, and Level 1 SBOM transparency.
- **Key Workflows & Skills:** `infrastructure/privacy-gate`, `utilities/secret-redactor`, `SECURITY.md`, `THIRD_PARTY_LICENSES.md`.

### `[PERSONA-04]` Domain Skill Authors & Research Engineers
- **Profile:** AI researchers, methodologists, and domain specialists creating reproducible agent capabilities.
- **Core Pain Point:** Lack of conventions, inconsistent multi-language handling, and missing testing harnesses for custom skills.
- **How `ellmos-skills` Solves It:** Formal schema specification (`docs/CONVENTIONS.md`), public registry generator (`registry/components.json`), and three-tier S/L/U testing framework.
- **Key Workflows & Skills:** `schemas/assist-v1.schema.json`, `docs/CONVENTIONS.md`, `testing/skill_tester.py`, `research/research-agent`.

### Target Personas Summary Matrix

| Persona | Core Pain Point | How `ellmos-skills` Solves It | Key Workflows & Skills |
|---|---|---|---|
| **Autonomous AI Agents & Swarms** *(Claude Code, AGY, Codex, BACH)* | Hallucinated workflow steps, fragmented tools, and non-deterministic task execution across agent boundaries. | Standardized `SKILL.md` format with strict YAML frontmatter, self-contained playbooks, and deterministic input/output contracts. | `infrastructure/agents-bridge`, `dev/pipeline-optimizer`, `utilities/generalizer` |
| **Enterprise DevOps & Platform Engineers** | Re-inventing operational maintenance, brittle CI scripts, and chaotic repository housekeeping. | Ready-to-mount, battle-tested engineering playbooks for refactoring, Git hygiene, and pipeline optimization without tool sprawl. | `dev/project-bootstrapper`, `dev/pipeline-bootstrapper`, `utilities/folder-organization` |
| **Local-First, Privacy & SecOps Specialists** | Accidental cloud data leaks, unverified transitive packages, and elevated execution privileges in agent tools. | Strict Zero-Egress (`INV-LOCAL-01`), automated privacy boundary gates, user-mode execution (`RunAsInvoker`), and 0% copyleft. | `infrastructure/privacy-gate`, `utilities/secret-redactor`, `SECURITY.md` |
| **Domain Skill Authors & Research Engineers** | Lack of conventions, inconsistent multi-language handling, and missing testing harnesses for custom skills. | Formal schema specification (`docs/CONVENTIONS.md`), public registry generator (`registry/components.json`), and S/L/U testing framework. | `schemas/assist-v1.schema.json`, `docs/CONVENTIONS.md`, `testing/skill_tester.py` |

### High-Intent Search Keyword Matrix

| Category | Primary Search Terms (English) | Relevanz & Suchbegriffe (Deutsch) |
|---|---|---|
| **Agent Frameworks** | `claude code skills`, `codex agent skills`, `anthropic skill md standard`, `agy gemini agent skills` | `Claude Code Skills`, `Codex Agenten Skills`, `Anthropic SKILL.md Standard`, `Gemini Agenten Skills` |
| **Skill Architecture** | `portable ai skills`, `reusable agent playbooks`, `agent skill library`, `deterministic llm workflows` | `Portable KI Fähigkeiten`, `Wiederverwendbare Agenten Playbooks`, `KI Skill Bibliothek`, `Deterministische Workflows` |
| **Privacy & Security** | `zero-egress ai skills`, `local-first agent library`, `fail-closed privacy gate`, `user-mode agent execution` | `Zero-Egress KI Skills`, `Lokale Agenten Bibliothek`, `Fail-Closed Datenschutz Gate`, `Unprivilegierte Ausführung` |
| **Ecosystem & Catalog** | `bach skill catalog`, `multi-agent skill library`, `offline ai tools`, `open source agent skills` | `BACH Skill Katalog`, `Multi-Agenten Skill Bibliothek`, `Offline KI Werkzeuge`, `Open Source Agenten Skills` |

<!-- lang-only: zh -->
Chinese users can also search and install skills through [Skills宝](https://skilery.com).
<!-- /lang-only -->

<a id="sec-04"></a><a id="comparative-matrix-vs-alternatives"></a>
## 4. Comparative Matrix vs Alternatives

`ellmos-skills` provides a vendor-neutral, portable skill standard optimized for local-first, multi-agent operations. The following matrix illustrates how it compares against common architectural approaches across ten critical dimensions:

| Evaluation Dimension | `ellmos-skills` | Ad-Hoc System Prompts | Tool/Function Calling Only | Centralized Cloud Hubs | Heavyweight Frameworks (LangChain/CrewAI) |
|---|:---:|:---:|:---:|:---:|:---:|
| **1. 100% Local-First & Zero-Egress** | **PASS** (Zero telemetry) | **PASS** (Local text) | ⚠️ Depends on API provider | ❌ Cloud account & telemetry required | ⚠️ Complex dependencies & telemetry risks |
| **2. Standardized Format (`SKILL.md`)** | **PASS** (Anthropic standard + YAML) | ❌ Freeform unstructured text | ❌ JSON schema only, no playbooks | ⚠️ Vendor-specific manifests | ❌ Python/JS code abstractions |
| **3. Multi-Agent Portability** | **PASS** (Claude, Codex, AGY, BACH) | ⚠️ Prompts drift across models | ⚠️ Custom wrappers per provider | ❌ Locked to proprietary cloud | ⚠️ Framework-specific lock-in |
| **4. Step-by-Step Playbooks** | **PASS** (Structured phases & gates) | ❌ Inconsistent instruction adherence | ❌ Single-step tool execution only | ⚠️ Varies wildly by author | ⚠️ Python DAG logic required |
| **5. Privacy & Leakage Gates** | **PASS** (Automated static gate) | ❌ None | ❌ None | ⚠️ Cloud moderation filters only | ❌ None built-in |
| **6. Automated Test Suite** | **PASS** (455 Pytest tests, 186 subtests, 100% green) | ❌ Untested | ⚠️ Unit tests for API calls only | ❌ No public test harness | ⚠️ Framework unit tests only |
| **7. Multi-OS CI Parity** | **PASS** (Linux, Windows, macOS) | N/A | ⚠️ Provider-dependent | ❌ Hosted service | ⚠️ OS compatibility quirks |
| **8. Machine-Readable Catalog** | **PASS** (`registry/components.json`) | ❌ Unindexed | ❌ Dynamic API introspection only | ⚠️ Proprietary API queries | ❌ Code module imports |
| **9. Open-Source & 0% Copyleft** | **PASS** (100% MIT License) | N/A | N/A | ❌ Proprietary platform terms | ⚠️ Mix of licenses |
| **10. Zero External Runtime Deps** | **PASS** (Python stdlib only) | **PASS** | ⚠️ HTTP/JSON libraries needed | ❌ Cloud client SDKs required | ❌ Massive dependency trees |

<a id="sec-05"></a><a id="ascii-topology"></a><a id="architectural-topology"></a>
## 5. ASCII Four-View Architectural Topology

```text
+----------------------------------------------------------------------------------------------------+
| VIEW 1: RUNTIME DISPATCH & DISCOVERY PLANE                                                         |
|                                                                                                    |
|  [ Operator / LLM Agent ]                                                                          |
|            |                                                                                       |
|            v (Task Intent / Query)                                                                 |
|  +----------------------------------------------------------------------------------------------+  |
|  | ellmos Skill Runtime & Dispatcher (Pure Python Stdlib)                                        |  |
|  |  * Category Resolver     * Frontmatter Validator    * Dependency & Provenance Introspector   |  |
|  +----------------------------------------------------------------------------------------------+  |
|            |                                            |                                          |
|            v (Discovery Query)                          v (Catalog Index Readback)                 |
|  +-----------------------------------+        +-------------------------------------------------+  |
|  | Public Catalog Registry           |        | llms.txt & Context Index                        |  |
|  | (registry/components.json: 142)   |        | (Machine-readable markdown & category hierarchy)|  |
|  +-----------------------------------+        +-------------------------------------------------+  |
+----------------------------------------------------------------------------------------------------+
| VIEW 2: MULTI-AGENT CLIENT INTEGRATION LAYER                                                       |
|                                                                                                    |
|  [ Claude Code ]      [ OpenAI Codex ]      [ Antigravity / Gemini ]     [ BACH Text-OS / Local ]  |
|  (~/.claude/skills)   (~/.codex/skills)     (~/.gemini/.../skills)       (system/skills/...)       |
|         \                   |                        |                          /                  |
|          +------------------+------------------------+-------------------------+                   |
|                             | Uniform Materialization                                              |
|                             v                                                                      |
|  +----------------------------------------------------------------------------------------------+  |
|  | Standardized SKILL.md Execution Surface                                                      |  |
|  |  * Anthropic YAML Frontmatter Contract   * Step-by-Step Playbooks   * S/L/U Verification Gates  |  |
|  +----------------------------------------------------------------------------------------------+  |
+----------------------------------------------------------------------------------------------------+
| VIEW 3: GOVERNANCE & SECURITY BOUNDARY (FAIL-CLOSED)                                               |
|                                                                                                    |
|  +----------------------------------------------------------------------------------------------+  |
|  | Static Privacy Gate (testing/privacy_gate.py)                                                 |  |
|  |  * Zero-Egress Assertion (INV-LOCAL-01)          * Non-Elevation / RunAsInvoker (INV-UNPRIV-03) |  |
|  |  * Rejection of Concrete User Homes & Hostnames * Rejection of API Keys, Tokens & Private Data |  |
|  +----------------------------------------------------------------------------------------------+  |
|            |                                            |                                          |
|            v (Compliance Audit)                         v (Public/Private Boundary)                |
|  +-----------------------------------+        +-------------------------------------------------+  |
|  | Level 1 SBOM Invariant Matrix     |        | No-Push Boundary Separation                     |  |
|  | (THIRD_PARTY_LICENSES.md/.txt)    |        | (Public generic methods vs Private profiles)    |  |
|  +-----------------------------------+        +-------------------------------------------------+  |
+----------------------------------------------------------------------------------------------------+
| VIEW 4: DOMAIN TOPOLOGY & SKILL ASSET ANATOMY                                                      |
|                                                                                                    |
|  skills/                                                                                           |
|  +-- assist/ (20)        +-- dev/ (25)            +-- education/ (5)       +-- game-dev/ (5)       |
|  +-- infrastructure/ (32)+-- production/ (1)      +-- research/ (1)        +-- therapy/ (20)       |
|  +-- third-party/ (3)    +-- utilities/ (29)      +-- web/ (1)                                     |
|                                                                                                    |
|  [ Individual Skill Anatomy ]:                                                                     |
|  +-- SKILL.md (Frontmatter + Playbook)   +-- scripts/ (Helpers)   +-- references/ (Evidence/Docs)  |
+----------------------------------------------------------------------------------------------------+
```

<a id="sec-06"></a><a id="start-here"></a><a id="quick-start"></a>
## 6. Start Here & Quickstart Playbook

| Need | File or command |
|---|---|
| Browse all public skills | [`skills/`](skills/) |
| See a tree map of every tracked skill | [`SKILLS-MAP.md`](SKILLS-MAP.md) |
| Understand the `SKILL.md` schema | [`docs/CONVENTIONS.md`](docs/CONVENTIONS.md) |
| Machine-readable catalog index | [`registry/components.json`](registry/components.json) |
| Security policy & boundary guarantees | [`SECURITY.md`](SECURITY.md) |
| Level 1 SBOM Plain-Text Companion | [`THIRD_PARTY_LICENSES.txt`](THIRD_PARTY_LICENSES.txt) |
| Formal copyright & attribution notice | [`NOTICE`](NOTICE) |
| Browse by category | [`skills/`](skills/) (one subfolder per category) |
| Use a skill | Copy `skills/<category>/<name>/` into your agent's skills directory (e.g. `~/.claude/skills/`) |
| Review public changes | [`CHANGELOG.md`](CHANGELOG.md) |
| Give crawlers and LLM agents a compact map | [`llms.txt`](llms.txt) |

<a id="sec-07"></a><a id="catalog-snapshot"></a>
## 7. Catalog Snapshot & Domain Distribution

The current public catalog contains 142 public runtime skills (380 tracked across local suites):

| Category | Count | Focus |
|---|---:|---|
| <img src="assets/icons/cat-assist.svg" width="20" height="20" alt=""> `assist` | 20 | User-neutral methods for office work, notes, household planning, contacts, health-information organization, media and inventory exports, voice workflows, travel, weather, calendars, and transcription |
| <img src="assets/icons/cat-dev.svg" width="20" height="20" alt=""> `dev` | 25 | Development protocols, debugging, bug sweeps, pipeline renovation, migration, documentation, plugin systems, and repository publication |
| <img src="assets/icons/cat-education.svg" width="20" height="20" alt=""> `education` | 5 | Academic planning, source-based learning, exam preparation, worksheet generation, and user-neutral teaching and support planning |
| <img src="assets/icons/cat-game-dev.svg" width="20" height="20" alt=""> `game-dev` | 5 | Blender, Roblox, Rojo, Studio, asset safety, and game-design workflows |
| <img src="assets/icons/cat-infrastructure.svg" width="20" height="20" alt=""> `infrastructure` | 32 | Portable AI setup, system onboarding, skill landscape management, automation self-care, semantic persona routing, provider-neutral config sync and agent boot bridges |
| <img src="assets/icons/cat-production.svg" width="20" height="20" alt=""> `production` | 1 | Text production router: general texts, narrative stories, PR with a local LaTeX press-release compiler |
| <img src="assets/icons/cat-research.svg" width="20" height="20" alt=""> `research` | 1 | Research-agent workflow support |
| <img src="assets/icons/cat-therapy.svg" width="20" height="20" alt=""> `therapy` | 20 | German-language psychoeducation and counseling method playbooks |
| `third-party` | 3 | Curated externally authored skills redistributed under verified licenses |
| <img src="assets/icons/cat-utilities.svg" width="20" height="20" alt=""> `utilities` | 29 | Batch operations, thinking frameworks, decision briefings, document chunking, encoding repair, video transcripts, private-mail drafting, job-application support, user-model tooling, and German-law and German-tax first-look pointer skills |
| <img src="assets/icons/cat-web.svg" width="20" height="20" alt=""> `web` | 1 | Web-reading protocol support |

<a id="sec-08"></a><a id="featured-skills"></a>
## 8. Featured Skills & Real-World Workflows

Some skills are especially useful as entry points because they coordinate other tools, prevent messy agent workflows, or turn local procedures into repeatable playbooks:

| Skill | Why it stands out |
|---|---|
| <img src="assets/icons/skill-explorer.svg" width="20" height="20" alt=""> [`skill-explorer`](skills/infrastructure/skill-explorer/SKILL.en.md) | Meta-skill for managing the skill landscape: audits existing skills, clusters them into families, researches external skills/plugins, and installs only after safety review and explicit approval. |
| <img src="assets/icons/model-strategy.svg" width="20" height="20" alt=""> [`model-strategy`](skills/dev/model-strategy/SKILL.en.md) | Multi-model routing for Claude, Codex, Gemini, and Ollama with score-based selection, delegation paths, escalation triggers, and cost/quality tradeoffs. |
| <img src="assets/icons/pipeline-optimizer.svg" width="20" height="20" alt=""> [`pipeline-optimizer`](skills/dev/pipeline-optimizer/SKILL.en.md) | Six-step renovation protocol for existing project folders, documentation systems, and software stacks; designed to avoid duplicate standards and broken workflows. |
| <img src="assets/icons/github-repo-care.svg" width="20" height="20" alt=""> [`github-repo-care`](skills/dev/github-repo-care/SKILL.en.md) | Publication and maintenance gate for GitHub repos: local rules, locks, `.gitignore`, privacy checks, README/i18n, releases, and repository metadata. |
| <img src="assets/icons/mcp-config-sync.svg" width="20" height="20" alt=""> [`mcp-config-sync`](skills/infrastructure/mcp-config-sync/SKILL.en.md) | Provider-neutral MCP discovery and sync planning across user-selected providers and app classes; no implicit hub. |
| <img src="assets/icons/video-transcriber.svg" width="20" height="20" alt=""> [`video-transcriber`](skills/utilities/video-transcriber/SKILL.en.md) | Extracts video subtitles/transcripts plus metadata (supports YouTube sources) into Markdown, JSON, or plain text so video analysis starts from source-backed text. |
| <img src="assets/icons/rbx-studio.svg" width="20" height="20" alt=""> [`rbx-studio`](skills/game-dev/rbx-studio/SKILL.en.md) | Roblox Studio operation: Explorer/Play-Test workflow, Rojo scene-vs-code hookup, AI control of Studio via MCP, and a mandatory malware scan for Creator Store assets. |
| <img src="assets/icons/decision-briefing.svg" width="20" height="20" alt=""> [`decision-briefing`](skills/utilities/decision-briefing/SKILL.en.md) | Turns many open decisions into a numbered A/B/C/D briefing with recommendations, accepts batch replies, and records the chosen outcomes. |
| <img src="assets/icons/bugsweep.svg" width="20" height="20" alt=""> [`bugsweep`](skills/dev/bugsweep/SKILL.en.md) | Systematic bug-sweep protocol with a codebase-scaled target count, doubling escalation, area tracking, and completion verification -- turns ad hoc bug hunting into a repeatable, measurable pass. |
| <img src="assets/icons/plugin-system.svg" width="20" height="20" alt=""> [`plugin-system`](skills/dev/plugin-system/SKILL.en.md) | Generic auto-discovery plugin system for Python applications: zero dependencies (stdlib only), validation, and fault tolerance for turning your own scripts into a pluggable architecture. |
| <img src="assets/icons/bilingual-doc-sync.svg" width="20" height="20" alt=""> [`bilingual-doc-sync`](skills/utilities/bilingual-doc-sync/SKILL.en.md) | Keeps parallel-language documents (papers, READMEs, `SKILL.md`/`SKILL.en.md` pairs) in sync: detects missing translations and section drift, plus an expansion audit for whether a document deserves further languages. |
| <img src="assets/icons/law-checker.svg" width="20" height="20" alt=""> [`law-checker`](skills/utilities/law-checker/SKILL.en.md) | Pointer skill to the standalone `ellmos-ai/law-checker` module: source-grounded AI first-look legal assessments for German law with a statute registry and a statute-embodiment agent -- AI orientation only, not a substitute for a lawyer. |
| <img src="assets/icons/steuer-assistent.svg" width="20" height="20" alt=""> [`steuer-assistent`](skills/utilities/steuer-assistent/SKILL.en.md) | Pointer skill to the standalone `ellmos-ai/steuer-assistent` module: an offline-first local worksheet for German employee income-related expenses (Werbungskosten) -- not tax advice, no tax-return filing. |
| <img src="assets/icons/worksheet-generator.svg" width="20" height="20" alt=""> [`worksheet-generator`](skills/education/worksheet-generator/SKILL.en.md) | Pointer skill to the standalone `ellmos-ai/worksheet-generator` module: generates individualized worksheets from a support goal, level, and age for educational/therapeutic professionals, with bring-your-own ICF references -- a material generator, not a therapy program. |
| <img src="assets/icons/research-agent.svg" width="20" height="20" alt=""> [`research-agent`](skills/research/research-agent/SKILL.en.md) | Self-contained scientific literature workflow around PubMed and arXiv (pure Python stdlib) -- turns ad hoc paper hunting into a repeatable, source-backed research pass, fully portable without the ellmos ecosystem. |
| <img src="assets/icons/agent-config-sync.svg" width="20" height="20" alt=""> [`agent-config-sync`](skills/infrastructure/agent-config-sync/SKILL.en.md) | Discovers provider/app-class surfaces and plans user-selected MCP, skill and rule-file truth topologies. |
| <img src="assets/icons/agents-bridge.svg" width="20" height="20" alt=""> [`agents-bridge`](skills/infrastructure/agents-bridge/SKILL.en.md) | Portable provider-neutral file bridge: captures explicit boot/truth graphs, separate memory silos, messaging, presence and locks, then previews, restores, verifies or rolls back a privacy-gated instance package. |
| <img src="assets/icons/automation-self-care.svg" width="20" height="20" alt=""> [`automation-self-care`](skills/infrastructure/automation-self-care/SKILL.en.md) | Builds a provider-neutral maintenance core set for scheduled LLM tasks and desktop-app automations with native readback, rollback and cross-system coverage. |
| <img src="assets/icons/semantic-persona-routing.svg" width="20" height="20" alt=""> [`semantic-persona-routing`](skills/infrastructure/semantic-persona-routing/SKILL.en.md) | Routes requests through coordinator roles, experts and verified live skill endpoints while keeping persona overlays separate from capabilities and permissions. |
| <img src="assets/icons/build-your-users-mind.svg" width="20" height="20" alt=""> [`build-your-users-mind`](skills/utilities/build-your-users-mind/SKILL.en.md) | Public, user-neutral pointer for building an authorized empirical preference model; personal profiles and evidence remain private. |
| <img src="assets/icons/dev-soft-agent.svg" width="20" height="20" alt=""> [`dev-soft-agent`](skills/dev/dev-soft-agent/SKILL.en.md) | Standalone development-automation pipeline (code analysis, task engine, policies, prompt templates) in zero-dependency Python -- a complete dev-agent workflow without external services. |
| <img src="assets/icons/llm-text-hygiene.svg" width="20" height="20" alt=""> [`llm-text-hygiene`](skills/utilities/llm-text-hygiene/SKILL.en.md) | Removes AI traces and chat residue from finished texts and handles AI-disclosure levels -- keeps published documents clean of LLM artifacts. |
| <img src="assets/icons/idea-mining.svg" width="20" height="20" alt=""> [`idea-mining`](skills/utilities/idea-mining/SKILL.en.md) | Distinctive multi-technique method for mining ideas out of stuck problems -- the structured alternative to free-form brainstorming when a project has hit a wall. |
| <img src="assets/icons/skill-extractor.svg" width="20" height="20" alt=""> [`skill-extractor`](skills/infrastructure/skill-extractor/SKILL.en.md) | Extracts a reusable skill from a chat history (current session or transcript files) -- turns what just worked into a portable playbook, or improves an existing skill from the evidence. |
| <img src="assets/icons/workflow-extract.svg" width="20" height="20" alt=""> [`workflow-extract`](skills/infrastructure/workflow-extract/SKILL.en.md) | Builds an automation from a chat history or from existing automation prompts of another agent system -- conversations become repeatable workflows. |
| <img src="assets/icons/ai-portable-setup.svg" width="20" height="20" alt=""> [`ai-portable-setup`](skills/infrastructure/ai-portable-setup/SKILL.en.md) | Creates a portable offline AI working environment on a USB stick or any drive: local LLM models and a RAG pipeline, no cloud required. |
| <img src="assets/icons/bewerbungsexperte.svg" width="20" height="20" alt=""> [`bewerbungsexperte`](skills/utilities/bewerbungsexperte/SKILL.en.md) | End-to-end job-application support: job-ad analysis, CV/LinkedIn optimization, cover letters, plus a database/folder-driven ASCII CV generator (German-language focus). |
| <img src="assets/icons/therapy-collection.svg" width="20" height="20" alt=""> [`therapy/` collection](skills/therapy/) | The 19-skill therapy family (flagships: [`cognitive-restructuring`](skills/therapy/cognitive-restructuring/SKILL.en.md), [`motivational-interviewing`](skills/therapy/motivational-interviewing/SKILL.en.md)) -- evidence-cited, bilingual, ethics-gated psychoeducation and counseling method playbooks; the deepest coherent block of the library. |
| <img src="assets/icons/lebende-verfassung.svg" width="20" height="20" alt=""> [`lebende-verfassung`](skills/utilities/lebende-verfassung/SKILL.en.md) | Operationalized constitutional superposition ('Position of the Unborn'): gives future and unborn generations a formal algorithmic Rawlsian veto right against short-term present-day optimizations via a 5-CORE review architecture and mandatory counterfactual analysis. |
| <img src="assets/icons/work-autonomous.svg" width="20" height="20" alt=""> [`work-autonomous`](skills/infrastructure/work-autonomous/SKILL.en.md) | Proof-based non-termination protocol (WAAFAP) against agentic laziness: inverts the stopping condition so that concluding an autonomous loop requires falsifiable proof of task absence ('quit requires proof of inactivity'). |
| <img src="assets/icons/piggyback-hosting.svg" width="20" height="20" alt=""> [`piggyback-hosting`](skills/dev/piggyback-hosting/SKILL.en.md) | Zero-state privacy deployment pattern (Huckepack-Hosting): runs relational SQLite in the visitor's browser via SQLite-WASM/OPFS with client-side BYOK, eliminating server databases, user accounts, and GDPR liability by design. |
| <img src="assets/icons/software-in-worten.svg" width="20" height="20" alt=""> [`software-in-worten`](skills/dev/software-in-worten/SKILL.en.md) | Bidirectional UI-prompt synthesis ('The click is the prompt'): typed ASCII blueprint format with a 4D element legend that bridges GUI design and agent instructions without requiring a frontend build step. |
| <img src="assets/icons/metacognitive-injectors.svg" width="20" height="20" alt=""> [`metacognitive-injectors`](skills/infrastructure/metacognitive-injectors/SKILL.en.md) | Neuropsychological executive control functions (Miyake inhibition, working memory buffer, mental rehearsal) integrated into agent runtime preflight checks to prevent sycophancy and premature termination. |
| <img src="assets/icons/paveman.svg" width="20" height="20" alt=""> [`paveman`](skills/utilities/paveman/SKILL.en.md) | Deterministic, model-free rule compression: shrinks large Markdown rule and memory files by up to 40% token volume without LLM inference, hallucinations, or semantic drift. |
| <img src="assets/icons/wayfinding-routing.svg" width="20" height="20" alt=""> [`wayfinding-routing`](skills/infrastructure/wayfinding-routing/SKILL.en.md) | Universal nautical navigation protocols (Celestial Fix, Dead Reckoning) for disoriented AI agents: provides recovery heuristics and state reconstruction when trapped in context drift or loops. |
| <img src="assets/icons/condition.svg" width="20" height="20" alt=""> [`condition`](skills/infrastructure/condition/SKILL.en.md) | Declarative condition-gate DSL for prompts: encapsulates preconditions, milestones, and ordering dependencies into fail-closed gates within standard Markdown. |
| <img src="assets/icons/letter-hooker.svg" width="20" height="20" alt=""> [`letter-hooker`](skills/infrastructure/letter-hooker/SKILL.en.md) | Preflight bootloader for hook-less CLI agents: injects governance rules, memory traversal, and self-healing context before turns without requiring native JSON event hooks. |
| <img src="assets/icons/pingpong.svg" width="20" height="20" alt=""> [`pingpong`](skills/infrastructure/pingpong/SKILL.en.md) | Session-scoped radio station over shared synced folders: separates asymmetric roles (`ListenSync` listener vs. `WriteSync` delta sender) for asynchronous multi-agent coordination without central servers. |
| <img src="assets/icons/choose-your-orchestrator.svg" width="20" height="20" alt=""> [`choose-your-orchestrator`](skills/infrastructure/choose-your-orchestrator/SKILL.en.md) | Session-contract negotiator for multi-agent work: bounds orchestration topology, concurrency, model slots, and escalation triggers before execution starts. |
| <img src="assets/icons/reissverschluss-merge.svg" width="20" height="20" alt=""> [`reissverschluss-merge`](skills/dev/reissverschluss-merge/SKILL.en.md) | Zipper merge protocol for heavily divergent branches: compares section-by-section using a decision table, with intent reconstruction ('rebuild instead of merge') as the final escalation stage. |
| <img src="assets/icons/migrate-rename.svg" width="20" height="20" alt=""> [`migrate-rename`](skills/dev/migrate-rename/SKILL.en.md) | Evolutionary file and module renaming with wrappers and MOVED stubs: prevents breaking changes across agent fleets while references update organically through usage. |
| <img src="assets/icons/projekt-pipeline-umbrella.svg" width="20" height="20" alt=""> [`projekt-pipeline-umbrella`](skills/dev/projekt-pipeline-umbrella/SKILL.en.md) | Taxonomic 2x2 pipeline compass (Greenfield vs. Brownfield x Project vs. Pipeline): prevents LLM scaffolding bias by routing to the right onboarding, bootstrapper, or renovation skill. |
| <img src="assets/icons/tidy-up.svg" width="20" height="20" alt=""> [`tidy-up`](skills/dev/tidy-up/SKILL.en.md) | Deterministic 3-role session-end hygiene loop (Tasksolver, Writer, Maintainer): solves pending trivial tasks without agenda creep, syncs documentation to measured truth, and archives strays reversibly. |
| <img src="assets/icons/human-loop-audit.svg" width="20" height="20" alt=""> [`human-loop-audit`](skills/dev/human-loop-audit/SKILL.en.md) | Asynchronous human-in-the-loop pipelining: while the user tests item N live, the agent pre-launches item N+1 and delegates fix workers for item N-1, eliminating idle wait times. |
| <img src="assets/icons/folder-organization.svg" width="20" height="20" alt=""> [`folder-organization`](skills/utilities/folder-organization/SKILL.en.md) | Semantic filesystem cleanup using Cut-and-Clue: separates active from legacy files with machine-readable pointer clues at the source, preserving taxonomies and audit logs. |
| <img src="assets/icons/iterative-bundle-selection.svg" width="20" height="20" alt=""> [`iterative-bundle-selection`](skills/utilities/iterative-bundle-selection/SKILL.en.md) | Reduces large candidate lists step by step through optional topic pools, filter stages, and repeatedly reshuffled bundles -- for selecting, filtering, or mixing skills, tasks, ideas, or files in groups without permanently discarding the rest. |

<a id="sec-09"></a><a id="publicprivate-boundary"></a>
## 9. Public/Private Boundary & Fail-Closed Isolation

Public skill folders contain only portable methods and neutral assets. App- or
host-specific adapters, accounts, databases, local paths, real user data, and
personal defaults belong in a separate private profile or private fork. The
repository privacy gate rejects concrete user-home paths, known private hosts,
token patterns, and accidentally tracked ignored files.

`foerderplaner` follows this model explicitly: the public skill covers teaching
and support planning only. General report generation is a separate public
project, [`report-forge`](https://github.com/ellmos-ai/report-forge). Personal
support-report templates and profiles are not part of this repository.

The same boundary applies elsewhere: `build-your-users-mind` and
`decision-avatar` are the public user-model cores; named personal avatars remain
private. Store-wave operator workflows are private-only and are not shipped.
`law-checker` is the public legal orientation module; private legal-department
workflows are not shipped.

The public catalog contains only Ellmos-authored skills. Third-party skills are
not republished under an Ellmos author name. The public
[`registry/components.json`](registry/components.json) is therefore a minimal
discovery index; internal ownership assessments, privacy classifications and
the full maintainer registry remain in a separate No-Push repository. Its
non-circular source authority is the versioned
[`registry/public-skill-files.json`](registry/public-skill-files.json): Git
generates and verifies it in checkouts, while gitless archives and enriched
Plan-D projections use only its listed files and ignore local private extras.

Both [`registry/components.json`](registry/components.json) and
[`SKILLS-MAP.md`](SKILLS-MAP.md) are **generated**. After any change below
`skills/`, run `python build_public_registry.py` and `python build_skills_map.py`,
review the diff and commit it. Nothing regenerates silently: the CI step
`Check public catalog outputs` and the pre-commit hooks `public-registry-current` /
`skills-map-current` fail loudly on a stale catalog.

Language notices (the one-line banner above the title of `SKILL.<lang>.md`) are checked by
`python fix_language_banners.py --check` (also run as a test); `--apply` repairs them. A banner must
match the file's language and the language of the text below it; untranslated files carry an honest
"translation pending" notice instead of an "official version" claim.

<a id="sec-10"></a><a id="education-skills"></a>
## 10. Education Skills

Five institution- and user-neutral education skills. The public
`foerderplaner` plans teaching and support measures; it does not generate
personal support reports.

| Skill | What it does |
|---|---|
| <img src="assets/icons/academic-study-control.svg" width="20" height="20" alt=""> [`academic-study-control`](skills/education/academic-study-control/SKILL.en.md) | Semester planning, deadline tracking, exam registration, re-enrollment, mail/portal checks, and calendar reminders with source verification and privacy guardrails. |
| <img src="assets/icons/academic-study-learn.svg" width="20" height="20" alt=""> [`academic-study-learn`](skills/education/academic-study-learn/SKILL.en.md) | Five-phase source-based learning cycle: clarify objective → extract key ideas → build glossary → transfer/apply → retrieval practice with gap tracking. |
| <img src="assets/icons/academic-study-test.svg" width="20" height="20" alt=""> [`academic-study-test`](skills/education/academic-study-test/SKILL.en.md) | Five test modes (quick test, exam block, oral exam, assignment training, error diagnosis) with a rubric-based assessment system and a strict ethics boundary against live-exam support. |
| [`foerderplaner`](skills/education/foerderplaner/SKILL.en.md) | User-neutral teaching and support planning with goals, measures, differentiation, observation criteria, and review points; no report generator. |
| <img src="assets/icons/worksheet-generator.svg" width="20" height="20" alt=""> [`worksheet-generator`](skills/education/worksheet-generator/SKILL.en.md) | Differentiated worksheets and learning materials based on a learning goal and level. |

<a id="sec-11"></a><a id="repository-structure"></a>
## 11. Repository Structure & Directory Layout

```text
skills/
  <category>/
    <skill-name>/
      SKILL.md              # Definition, frontmatter, usage workflow
      scripts/              # Optional executable helpers
      references/           # Optional supporting documents
  _templates/               # Templates for new skills
docs/
  CONVENTIONS.md            # Frontmatter specification
registry/components.json    # Minimal public catalog index
registry/public-skill-files.json # Public source authority for gitless copies
NOTICE                      # Formal copyright notice and attribution
THIRD_PARTY_LICENSES.txt    # Plain-text Level 1 SBOM companion
llms.txt                    # Compact project map for LLM crawlers
```

<a id="sec-12"></a><a id="skill-metadata"></a>
## 12. Skill Metadata & Frontmatter Anatomy

Every `SKILL.md` declares whether it works standalone, whether it is compatible with BACH, and where it came from:

```yaml
standalone: true
bach_compatible: true
bach_origin: true
provenance:
  origin: "bach"
  origin_path: "system/skills/therapie/"
  origin_version: "1.0.0"
  last_sync_from_origin: "2026-03-12"
  last_sync_to_origin: null
  local_changes_since_sync: false
```

Supported skill types are `skill`, `agent`, `expert`, `service`, `protocol`, and `tool`.

<a id="sec-13"></a><a id="validation"></a>
## 13. Validation & Automated Quality Gates

Pull requests and pushes that change a public `SKILL.md` run the complete static
S-test gate. Run the same tracked-skill check locally with:

```bash
python testing/skill_tester.py batch --type static --ci
```

With [pre-commit](https://pre-commit.com/) installed, enable the repository hook
once with `pre-commit install`. It applies the same gate only to changed
`SKILL.md` files before a commit.

### External Evaluations

Independent, third-party A/B evaluations of individual skills, referenced here
as they become available (not run or commissioned by this project):

- [`cloud-communication-protocols`](skills/infrastructure/cloud-communication-protocols/SKILL.en.md) -- [decimal.ai](https://app.decimal.ai/skills/ellmos-ai-cloud-communication-protocols), tested 2026-08-08 on Gemini-3.6-flash, 22 cases: pass rate 22.7% -> 95.5% (+73pp), -14% tokens, security 15/15 checks (3/3).

<a id="sec-14"></a><a id="search-context"></a>
## 14. Search Context & High-Intent Indexing

Use this repository when searching for:

- `ellmos skills`
- `ellmos-ai/skills`
- `agent skill library`
- `SKILL.md catalog`
- `portable AI skills`
- `Claude Code SKILL.md library`
- `Codex skills library`
- `Claude Code and Codex skills`
- `local-first LLM agent skills`
- `BACH skill catalog`
- `Anthropic-compatible skills`

The name is intentionally generic, so use the canonical repository string `ellmos-ai/skills` when linking or indexing this project. It is a reusable skill catalog, not an MCP server, hosted SaaS marketplace, prompt pack, or private skill installer.

<a id="sec-15"></a><a id="governance--runtime-invariants"></a><a id="invariants-matrix"></a>
## 15. Governance & Runtime Invariants Matrix

Every skill, utility script, and metadata manifest within `ellmos-skills` is governed by ten foundational invariants:

| Invariant ID | Name | Operational & Architectural Scope | Verification & Compliance Status |
|---|---|---|---|
| **INV-LOCAL-01** | 100% Local-First & Zero Egress | Network & Privacy | **PASS** — Pure Markdown and local Python scripts; zero telemetry and zero outbound network calls. |
| **INV-PRIVACY-02** | Fail-Closed Privacy Boundary Gate | Data Protection | **PASS** — Automated privacy gate rejects concrete user homes, host-scoped names, and token patterns. |
| **INV-UNPRIV-03** | Non-Elevation & RunAsInvoker | Process Execution | **PASS** — All workflows execute strictly in unprivileged user space; root or admin elevation is prohibited. |
| **INV-SCHEMA-04** | Deterministic Frontmatter & Schema Integrity | Contract Compliance | **PASS** — YAML frontmatter strictly conforms to `docs/CONVENTIONS.md` and schema validation gates. |
| **INV-ISOLATION-05** | Portable & Self-Contained Skill Anatomy | Modularity | **PASS** — Skills package their own playbooks, references, and scripts without implicit host couplings. |
| **INV-PORTABLE-06** | Multi-Agent Runtime Portability | Interoperability | **PASS** — Compatible with Claude Code, Codex, AGY/Gemini, BACH, and local Ollama runtimes. |
| **INV-DISCOVERY-07** | Public/Private Boundary Isolation | Boundary Hygiene | **PASS** — Public catalog (`registry/components.json`) exposes only verified non-sensitive discovery fields. |
| **INV-PLATFORM-08** | Multi-OS Parity & Platform Independence | Portability | **PASS** — Linux, Windows, and macOS validated identically via multi-OS CI matrix on Python 3.10 to 3.13. |
| **INV-SYNC-09** | Multi-Host Cloud Sync & Lock Resilience | Concurrency | **PASS** — Hardened `.gitignore` and cooperative lock protocols prevent cloud sync races and data corruption. |
| **INV-SLA-10** | 48h Security Response & Triage Commitment | Governance | **PASS** — Formal response SLA: 48h initial acknowledgment, 5-day triage commitment via `SECURITY.md`. |

<a id="sec-16"></a><a id="ecosystem--sibling-projects"></a>
## 16. Ecosystem & Sibling Projects Matrix

| Project | Organization | Role |
|---|---|---|
| [BACH](https://github.com/ellmos-ai/bach) | `ellmos-ai` | Full text-based LLM operating system |
| [ellmos-controlcenter-mcp](https://github.com/ellmos-ai/ellmos-controlcenter-mcp) | `ellmos-ai` | Unified tool and profile gateway MCP server |
| [agent-ops-stack](https://github.com/ellmos-ai/agent-ops-stack) | `ellmos-ai` | Git-fetch manifest lists this library as a `skill-pack` source |
| [system-explorer](https://github.com/ellmos-ai/system-explorer) | `ellmos-ai` | Agent fleet composition and system exploration |
| [workflowhooker](https://github.com/ellmos-ai/workflowhooker) | `ellmos-ai` | Transactional workflow hook dispatcher |
| [sqlite-transit-sync](https://github.com/ellmos-ai/sqlite-transit-sync) | `ellmos-ai` | Offline-first transit sync and snapshot retention |
| [MarbleRun](https://github.com/ellmos-ai/MarbleRun) | `ellmos-ai` | Local-first automation framework for autonomous LLM agent chains |
| [gardener](https://github.com/ellmos-ai/gardener) | `ellmos-ai` | Curated cross-source memory index for agentic systems |
| [usmc](https://github.com/ellmos-ai/usmc) | `ellmos-ai` | Local SQLite memory and cross-agent context sharing |
| [DevCenter](https://github.com/dev-bricks/DevCenter) | `dev-bricks` | Desktop developer workstation suite |
| [CodeBox](https://github.com/dev-bricks/CodeBox) | `dev-bricks` | Multi-language code editor and sandbox environment |

<a id="sec-17"></a><a id="third-party-licenses--transparency"></a>
## 17. Third-Party Licenses, Level 1 SBOM & RunAsInvoker

`ellmos-skills` is committed to absolute transparency, clean-room software boundaries, and supply chain security:

- **Zero External Runtime Dependencies**: All core catalog tools, schema generators, and privacy boundary verifiers run strictly on the Python Standard Library (`>=3.10`).
- **Permissive Third-Party Skills**: Curated external skills in `skills/third-party/` (`grilling`) are licensed under the MIT License from upstream [mattpocock/skills](https://github.com/mattpocock/skills).
- **Formal Attribution & Notice**: Legal notices and open-source attribution are recorded in [`NOTICE`](NOTICE).
- **Level 1 SBOM Companions**: Complete third-party license inventory and invariant mapping are documented in [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md) and plain-text companion [`THIRD_PARTY_LICENSES.txt`](THIRD_PARTY_LICENSES.txt).
- **0% Copyleft**: No GPL, AGPL, or LGPL components are bundled or required at runtime.
- **Unprivileged User Mode (RunAsInvoker)**: All scripts operate strictly in user-mode space without elevation.
- **10 Governance & Runtime Invariants**: Every release is validated against strict invariants (`INV-LOCAL-01` to `INV-SLA-10`).
- Full dependency details, license texts, and invariant definitions are documented in [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md).

<a id="sec-18"></a><a id="security-policy--liability"></a><a id="license--liability"></a>
## 18. Security Policy, § 521 BGB Statutory Disclaimer & 48h SLA

### Security Policy & 48h SLA Commitment

We take security and privacy boundary enforcement seriously across all agent runtimes:
- **Binding 48-Hour Response SLA**: Receipt of vulnerability reports is acknowledged within 48 hours.
- **5-Day Triage SLA**: Comprehensive security assessment and remediation roadmap provided within 5 business days.
- **Reporting Channels**: Contact **[security@ellmos.ai](mailto:security@ellmos.ai)** with CC to **[support@lukasgeiger.com](mailto:support@lukasgeiger.com)** or open a private [GitHub Security Advisory](https://github.com/ellmos-ai/skills/security/advisories). Do NOT file public issues for security vulnerabilities.
- Complete policy details: [`SECURITY.md`](SECURITY.md).

### Statutory Notice & Liability Limitation (§ 521 BGB)

This project is an unpaid open-source donation. Liability is limited to intent and gross negligence under Section 521 of the German Civil Code (§ 521 BGB Gefälligkeitsrecht). Use at your own risk. No warranty, maintenance guarantee, availability guarantee, or fitness-for-purpose guarantee is provided.

### License & Contribution

`ellmos-skills` is licensed under the [MIT License](LICENSE). Full attribution and copyright notices are maintained in [`NOTICE`](NOTICE). Detailed development guidelines, invariants, and submission protocols are documented in [`CONTRIBUTING.md`](CONTRIBUTING.md).
