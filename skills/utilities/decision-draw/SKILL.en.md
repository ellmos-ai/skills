---
name: decision-draw
version: 1.6.0
type: skill
author: Lukas Geiger + agy
created: 2026-09-13
updated: 2026-11-27
description: "Use when several bundled pending decisions should be presented for sign-off at once, e.g. \"decision draw\", /decision-draw, \"give me all decisions in their recommended form\", \"what does the whole thing look like if we agree to everything\", \"draw the big picture\". The default is the short form -- each decision written out in one or two sentences exactly as it reads under the recommendation, then an overall sign-off (\"looks good\") or a correction by number. Corrections are translated into individual decisions and booked via decision-briefing Phase 4. The detailed big picture (concept, interplay, implementation, appendix) only on explicit request. Do NOT use when alternatives per item must be debated -- that's decision-briefing; do NOT use for dependency graphs -- that's decision-path; do NOT use for discrete blocks with options and pro/con breakdown (even for tightly grouped decisions) -- that's decision-shot; do NOT use to work out a single choice -- that's decide."
visibility: public
language: en
standalone: true
anthropic_compatible: true
bach_compatible: false
bach_origin: false
category: utilities
tags: [entscheidung, kurzfassung, konzeptbild, gesamtabnahme, buendelung, zusammenspiel, ruecktransfer, workflow]
status: active
dependencies:
  tools: []
  services: []
  modules: [decide, decision-briefing, decision-path, decision-shot, decision-avatar]
provenance:
  origin: "custom"
  decision_ref: "Nutzerauftrag 2026-09-13"
---

<img src="banner.png" width="100%" alt="decision-draw banner">

# decision-draw — Big Picture and Overall Sign-Off for Bundled Decisions

## Optional native decision window

Run `python scripts/decision_viewer.py open /absolute/draw.json` for the standalone
file-based Tk viewer. Read [the format and consumer contract](references/viewer.md)
before creating or consuming a GUI decision. Default acceptance remains a draft;
only explicit Submit confirms all visible selections and comments. Ordinary
partial corrections retain the isolation rules below. Claim the file atomically
before any external effect; canonical booking remains decision-briefing Phase 4.

> **Status:** The Tk viewer is **not accepted natively**: the Tk path has never been executed, and its tests run headless with mocks. Open it for a user only after their explicit consent; until then use the HTML form (section "Decision document as a form").

> When five or ten decisions are pending, one easily gets lost in the weeds of
> isolated options. decision-draw does not show the alternatives; it writes out
> each decision briefly, exactly as it reads under the recommendation. The user
> signs off on the list as a whole or corrects specific items. The detailed big
> picture of how the systems work together afterwards is available on explicit
> request.

---

## Default: short form

> **User instruction (2026-11-14):**
> *"I want a short decision draw [...] To me that means: give me all decisions written out in their recommended form"*

Unless the detailed version is explicitly requested, a `decision-draw` consists of only three parts:

1. **Intro line:** one sentence on what it is about.
2. **Numbered list of all decisions:** per item a **plain-text title:** followed by one or two sentences that write out the decision exactly as it reads under the recommendation. Result form in the indicative ("The audit tool is brought up to the published version"), no situation report and no first-person narrative. A fallback only as a half-sentence, if the recommendation contains one ("…; otherwise …").
3. **Sign-off line:** "**Looks good** books all; otherwise number plus correction, the remaining items stay open."

The short form does not include concept, interplay, implementation tracks, a boundaries section, explanations of the back-transfer or the appendix table. Dependencies appear only where they change a decision, as a half-sentence in the affected item. The style rule below still applies: no codes, ticket numbers, paths, hashes or measurements in visible text.

The technical mapping (code, source, assumed variant) stays in the background and is only needed when booking via `decision-briefing` Phase 4. If the short form is stored as a file, the mapping goes at the end as a collapsed appendix (`<details>`). The back-transfer rules (no co-booking on partial corrections, mandatory table for corrections, write path only via Phase 4) apply to both versions.

Example (fictitious case: relaunch of a club website, as short form):

```markdown
Five pending decisions on the club website relaunch, each in its recommended form:

1. **Own domain for the club site:** The site moves from the free subdomain to its own domain; the old address forwards permanently and stays reachable in parallel for now if the new one fails.
2. **Secure access keys for the web server:** The web server pulls updates with a read-only key; running long-lived services are not restarted but report the pending update.
3. **Unified page layout:** All subpages use the same colors and fonts; departments keep leeway for their images.
4. **Fixed timezone in the event calendar:** Event times are calculated everywhere with a fixed configured timezone instead of the visitor device's.
5. **Public annual report:** The annual report is listed as public on the site so the newsletter's link check runs without warnings.

**Looks good** books all five; otherwise number plus correction, the rest stay open.
```

---

## Decision document as a form (build guide)

So that the user can click through a decision document inside the document itself (bulk acceptance, a note per item, save and send, a machine-readable answer file `ticket-master.decision-answers.v1`), `scripts/formular/build_form.py` turns a small data JSON (`form.schema.json`, example `example_form.json`) into **one self-contained HTML form**. The form is not rebuilt each time: write the data, run `build_form.py`. Per item a short context (250 characters), one sentence of effect per option, a recommendation with one reason and the mandatory fields cost/effort, risk/reversibility, deadline and consequence of "no"; anything longer only collapsible; every item also has the choice "question / more info needed". Depending on the decision type, three image modes (`bilder_modus`) are available: `serie` (default, 1–12 images), `polaroid` (2–12 cards with letters A, B, C... matching options for variant comparisons, selectable via click or keypress) and `swipe` (1–60 images sequentially as a deck with yes/no/question and mandatory confirmation of the overall summary for bulk reviews). The avatar prediction badge is displayed only after the user has made a choice, avoiding pre-decisional anchoring. The full guide covers the two routes (A: HTML form, B: Tk window with `draw.json`), the answer schema and the places to adapt for a new document: [references/formular.md](references/formular.md) (German). The same route applies to [decision-briefing](../decision-briefing/SKILL.en.md). **Opening and saving:** Never open the form directly as a file or with `Invoke-Item` (saving then shows a folder dialog); instead start `python <skill>/scripts/formular/serve_form.py <form.html> [--out-dir <target folder>]` as a background process. The local service (127.0.0.1 only) opens the form in the user's normal Edge, writes the answer file (`<document_id>.antwort.json`) and the answered copy (`<document_id>_BEANTWORTET.html`) into the target folder without a dialog when "Save and send" is clicked (default: the form's folder; set `--out-dir` if the document names a `zielordner`), and ends itself. The target folder is shown in the form after saving; tell the user. Without Python the form opens as a file and saves through download links, text and, last, the folder dialog (rule 9).

Mandatory rules from the incident of 2026-11-07 (reasons in the guide):

1. Nothing preselected (or explicitly marked as preselected).
2. An overall sign-off only after an explicit "yes" in the in-document dialog; never adopt it when restoring a saved draft.
3. List sensitive items (red, money, deletion, external effect, licence) before saving.
4. UI tests headless only, never through a visible browser or the Playwright MCP tools (a visible test browser once filled in the form by itself).
5. Deliver only after an independent check by another instance.
6. Book only through decision-briefing Phase 4; comparing with a sealed avatar forecast is optional.
7. Saving never depends on a dialog (rule 9 of the guide): download links, text to copy and "save draft" are in place before the folder dialog opens and stay after every abort or error; "saved" only after the files are completely written.
8. Short and decision-relevant (post template with limits and mandatory fields, anything longer only collapsible); the choice "question / more info needed" is never consent and blocks the overall sign-off.

---

## When to use

- Multiple interdependent decisions (from [decision-briefing](../decision-briefing/SKILL.md) or a decision briefing document) should not be grinded through as a tedious checklist of individual questions.
- The user wants to see how components actually interact in daily practice after implementation before approving them (then the detailed version).
- A cluster of tightly coupled decisions identified via the dependency graph ([decision-path](../decision-path/SKILL.md)) can be signed off together as a functional unit.
- Trigger words: `/decision-draw`, "give me all decisions in their recommended form", "what does the whole thing look like if we agree to everything", "draw the big picture", "overall decision concept", "decision draw", "how do the systems work together afterwards", "overall sign-off picture".
- Do **not** use:
  - When the user wants to evaluate distinct options per item and choose via letters (A/B/C) — that is done by [decision-briefing](../decision-briefing/SKILL.md).
  - For pure causality and bottleneck analysis in the terminal — that is done by [decision-path](../decision-path/SKILL.md).
  - For isolated option evaluations in 5-part discrete blocks (context, pro/con per option, recommendation) for single issues or tightly grouped questions — that is done by [decision-shot](../decision-shot/SKILL.md).
  - To methodically evaluate a single open policy question — that is done by [decide](../decide/SKILL.md).

---

## Boundaries in the Decision Family

| Skill | UX & Focus | Stance on Options | Sign-off Mode |
|---|---|---|---|
| `decision-briefing` | **Decomposes** into individual items | Shows all options A/B/C/D | Letter codes (`1A 2C 3B`) |
| `decision-path` | **Structures** causalities | Evaluates options in graph | Terminal diagnostics (ASCII) |
| `decision-draw` | **Short list of all decisions** in recommended form (default); cohesive target picture only on request | Describes **only the recommended variant** (alternatives linked or on request) | "Looks good" or correction by number/title |
| `decision-shot` | **Structured discrete blocks** (for single issues or tight groups) | Shows options with 2–4 pro/con bullet points | Executive decision / individual review |
| `decide` | **Works out** single issue | Evaluation matrix (criteria) | Analytical recommendation |

> **Core Rule:**
> `decision-draw` describes **exclusively the recommended variant**. The discarded alternatives have not vanished — they are documented in [decision-briefing](../decision-briefing/SKILL.md), [decision-shot](../decision-shot/SKILL.md), or linked tickets, and are referenced in the header table. A draw without this link takes away the user's choice instead of simplifying it. In the short form it is enough to supply the alternatives per item on request.

---

## Binding Style Rule: User-Facing Texts Without Shorthand Codes and Numbers

> **Canonical user instruction (Feedback 2026-09-13):**
> *"The decision draws are too technical for me; they need to be without numbers, which you know in the background or use for text generation [...]."*

1. **No technical abbreviations in visible user text:**
   In visible prose for human readers (bundle, concept, interplay, implementation, query), there must be **no** internal codes (such as `DO-A`, `SZ-A`, `LA-A`), no ticket numbers (`T-2026...`), no D-numbers (`D-2026...`), no relative paths, git hashes, or raw telemetry.
2. **Detailed version: 2–4 sentences of everyday language in first person per item** (in the short form one or two sentences in result form, see above):
   Each item in the bundle is phrased following the three-part structure:
   - *Situation:* What is the current starting point?
   - *Action ("I do..."):* What do I specifically plan / recommend doing?
   - *Fallback:* What happens if this fails, or what does the user decide next?
   *(Example: "Hermes currently supports only English for tasks. I will file an issue with Hermes and build a local workaround for us. There are currently unusable legacy sessions. I will attempt to recover them. If that fails, I will give you a random sample of 10 sessions and summarize them so you can decide if recovery is worthwhile.")*
3. **Descriptive plain-text titles for orientation:**
   Each item bears an intuitive title (e.g. *"Own Domain for the Club Site"*, *"Secure Access Keys for the Web Server"*). The user interacts via this title or provides an overall sign-off.
4. **Technical mapping exclusively in the appendix:**
   The translation between plain-text title, internal abbreviation, ticket ID, and ledger state happens **exclusively in a concluding appendix table** at the end of the document. Automated parsers and ledger back-transfer routines read from there, and only from there. In the short form the mapping stays in the background (collapsed at the end when stored as a file).

---

## Detailed Version (Eight Parts, Only on Request)

If the user explicitly asks for the detailed big picture ("detailed", "with interplay", "long version"), the draw follows this eight-part layout:

### 1. Bundle and Scope (in Plain Text)
Overview of bundled items in everyday language (first person, 2–4 sentences per item, no technical IDs/codes in text).

### 2. Concept
The target state in cohesive prose:
- What system landscape or workflow emerges when all recommendations are executed exactly as planned?
- No side-by-side option comparison, no subjunctive hedging ("one could also").
- Clear, confident indicative tense: This is how the system operates in its target state.

### 3. Interplay
The functional core of the skill:
- How do the decided components actually mesh together **after** implementation?
- Framed along a concrete end-to-end operational flow (e.g. "A ticket arrives → agent starts → backend assigns → deploy to host") rather than a static list of components.
- Clarifies data flows, interfaces, and operational responsibilities.

### 4. Implementation
The concrete sequence of rollout steps:
- What happens in practice, step by step?
- Inherits execution sequence and dependency logic directly from [decision-path](../decision-path/SKILL.md).
- Independent workstreams are represented honestly as parallel tracks (do not invent artificial causal chains; a bundle can consist of multiple parallel tracks). Sequential ordering is asserted only where substantiated dependencies or deadlines exist.
- Highlights gates, migration scripts, and validation checks.

### 5. What This Picture Does Not Cover
Boundary defense against false completeness:
- Which secondary questions, unresolved issues, or 🔴 confidences are deliberately excluded?
- Where are the boundary lines to neighboring systems?
- A picture that conceals its margins produces a false sense of safety.

### 6. Sign-Off
The user interaction:
- The user reviews the picture as a whole.
- Response option 1: **Explicit overall sign-off** ("Looks good", "Approved", "Implement everything as proposed"). Only in this case are all bundle items booked as decided.
- Response option 2: **Targeted correction in natural language or by plain title** ("No auto-restart for the web server", "Postpone the event calendar for now"). Triggers decomposition into discrete decisions; all uncorrected items remain open.

### 7. Back-Transfer
The systematic translation of user feedback into individual ledger entries:
- **No Automatic Co-Booking:** Unaltered items are booked **only upon explicit overall sign-off**. A partial correction is **not** an overall approval!
- **Isolation upon Correction:** If the user submits a correction, it is decomposed into individual decisions; all other items in the bundle remain strictly **open** (in source tickets / ledger) until the user accepts the adjusted picture as a whole or confirms remaining items individually.
- **Mandatory Back-Transfer Table:** Every partial feedback generates a structured evaluation table with four columns (Original Correction, Affected Keys, Domino Status, Open Ambiguities).
- **Exclusive Write Path via Phase 4:** `decision-draw` has **no** native write path to tickets or registers. Ledger updates occur **exclusively** via the standardized protocol in [decision-briefing](../decision-briefing/SKILL.md) Phase 4.

### 8. Appendix: Technical Reference Table (for Booking & Audit Only)
Compact table at the end of the document:
`| Plain Title | Internal Abbreviation / ID | Ticket Reference | Assumed Recommendation | Confidence | Link / Details |`

---

## Example, Detailed Version (Fictitious Case: Club Website Relaunch)

```markdown
# DECISION-DRAW: Club Website Relaunch & Operational Integrity

## 1. Bundle and Scope

- **Own Domain for the Club Site:** The site currently runs under a free subdomain that would be lost on a provider change. I will register an own domain and set up a permanent redirect for the old address. If the move fails, the old address stays reachable in parallel for now.
- **Secure Access Keys for the Web Server:** Persistent background processes run on the web server and can terminate uncleanly on hard updates. I will configure a read-only key and a reporting script that indicates updates without killing running services. If a service hangs, the watcher alerts operational monitoring directly.
- **Unified Page Layout:** The subpages currently use partly divergent colors and fonts. I will align them via a shared template while leaving the departments sufficient flexibility for their images.
- **Fixed Timezone in the Event Calendar:** Event times currently depend on the visitor's device. I will anchor a fixed timezone in the site settings so times match to the minute everywhere.
- **Public Annual Report:** The annual report is still marked internal on the site and triggers link-check warnings. I will correct visibility to public so the newsletter dispatch completes without errors.

---

## 2. Concept

We establish a clean, decoupled club site where the domain move is run as an independent
work step named `domain-move`. Redirects and certificates are cleanly maintained in a
relational SQLite database, while move decisions occur in two stages: the calendar
determines the free time windows, and the rule check picks the suitable window for the
switchover within them.

On the web server, the background services operate safely and reliably using a read-only
key; code updates are pulled automatically, and running services are gently notified
rather than violently terminated. The layout may remain department-specific where it
serves the purpose, while site-wide settings (such as the timezone in the event calendar
following the proven calendar pattern) are deterministically hard-wired. The annual report
remains the public accountability building block and retains its fixed place on the site.

---

## 3. Interplay

The five items do not form a serial causal chain; instead, they represent modular, decoupled pillars of daily site operations that interlock in parallel across the system:

- **Address & Move (`DO-A`):** The `domain-move` step decouples the address from the provider. When a visitor hits the old address, the redirect determines the target and the rule check selects the suitable landing page.
- **Layout & Server Access (`LA-A`, `SZ-A`):** While all subpages use consistent templates (`LA-A`; department-dependent images remain transparent), the web server runs its persistent background processes under validated settings. For updates, the server pulls code via read-only key (`SZ-A`); the site server restarts while long-running services gently notify the operations dashboard of update requirements.
- **Calendar Persistence & Event Times (`ZZ-A`):** The event calendar persists event times against a site-wide `settings` table following the calendar pattern. Calculations and reminders operate deterministically across all visitor profiles on the same IANA timezone.
- **Public Presentation (`JB-A`):** The nightly site builder validates the state of the content. The annual report is published cleanly under its corrected `public` declaration, triggering zero alerts in the link check.

---

## 4. Implementation

Rollout is structured into four independent, parallel workstreams:

- **Track A (Time-Critical — Deadline: before the next newsletter dispatch):**
  1. Align annual-report metadata to `public` (`JB-A`); discard Draft PR #2. Delays cannot be tolerated due to the nightly builder run, but the track is technically independent of all others.
- **Track B (Layout & Server Access — Parallelizable):**
  1. B1: Codify template targets in `<TEMPLATE_DIR>` (`LA-A`), synchronizing image quality to `high` across all departments.
  2. B2 (independent of B1): Install read-only key on the web server and set up the pull-and-report automation script (`SZ-A`).
- **Track C (Calendar Database — Parallelizable):**
  1. Implement the site-wide `settings` table migration in the event calendar following the calendar pattern (`ZZ-A`), to provide the clean basis for the downstream newsletter build.
- **Track D (Domain Move — Internal Multi-Stage Plan):**
  1. D1: Set up SQLite schema for redirects and certificates in the `domain-move` step (`DO-A` E1).
  2. D2: Carve out the redirect catalog as a script (`DO-A` E3) and bind the rule check for target selection (`DO-A` E2).
  3. D3: Switch over the domain move and bind it (`DO-A` E5, E6).

---

## 5. What This Picture Does Not Cover

- **Double Hall Booking:** The defect with doubly assigned hall times is addressed in a dedicated hotfix ticket.
- **Visitor Statistics:** The analytics view (`DO-A` E4) is deliberately not built yet, as long as the new domain reports no traffic.
- **Publishing Areas Outwards:** Merely deploying pages does not make new areas public; final visibility toggles remain reserved for the user.

---

## 6. Sign-Off

You can sign off on this relaunch as a whole or provide natural-language adjustments:
- **Explicit Overall Sign-Off:** "Looks good, implement exactly as proposed."
- **Example Corrections:** "No special handling for the web server: SZ-A needs full write access (A2) for direct updates", "Postpone ZZ-A for now, the newsletter can wait".

---

## 7. Back-Transfer

### Structured Back-Transfer Table:

| Original Correction (User Wording) | Affected Keys | Domino Status (dependent nodes affected) | Open Ambiguities |
|---|---|---|---|
| *"No special handling for the web server: SZ-A needs full write keys (A2) for direct updates, and LA-A should strictly align all templates to the main site (Group 1=A, 2=A)."* | `SZ-A`, `LA-A` *(Multi-hit)* | **`SZ-A`:** Flips from A1 to A2. Requires SSH write key on the web server, push rights in the site repo `club-site`, and security review of the background service.<br>**`LA-A`:** Group 1 flips from C to A. Group 2 flips from B to A. Group 3 remains B (`high`). | **`LA-A` Group 1:** Clarification required whether the departments' deliberate freedom should truly be revoked.<br>**`SZ-A`:** Unclear whether the write key applies to all repositories or exclusively to `club-site`. |

### Status of Untouched Items:
Unaltered items (`DO-A`, `ZZ-A`, `JB-A`) remain strictly **OPEN** until explicit overall approval.

---

## 8. Appendix: Technical Reference Table (for Booking & Audit Only)

| Plain Title | Internal Abbreviation / ID | Ticket Reference | Assumed Recommendation | Confidence | Link / Details |
|---|---|---|---|---|---|
| Own Domain for the Club Site | `DO-A` | `T-YYYYMMDD-NNNNNNNNN` | 1A / 2A / 3A / 4B / 5A / 6A | 🟢 | `docs/domain-move-concept.md` |
| Secure Access Keys for the Web Server | `SZ-A` | `T-YYYYMMDD-NNNNNNNNN` | A1 + script (report-only for long-lived services) | 🟢 | linked ticket |
| Unified Page Layout | `LA-A` | `T-YYYYMMDD-NNNNNNNNN` | 1C (justified) / 2B (dept.-dep.) / 3B (high) | 🟢 / 🟡 | linked ticket |
| Fixed Timezone in the Event Calendar | `ZZ-A` | `T-YYYYMMDD-NNNNNNNNN` | A (site-wide settings like the calendar) | 🟢 | linked ticket |
| Public Annual Report | `JB-A` | `T-YYYYMMDD-NNNNNNNNN` | A (align declaration to public, status quo) | 🟢 | linked ticket |

*Note: All discarded alternatives remain documented in the Ticket-Master decision briefing.*
```

---

## Practical Rules

1. **Avoid Subjunctive Phrasing in Concept:** Describe the system as if already built. The user needs total clarity on the end state, not theoretical possibilities.
2. **Causality Precedes Chronology:** Execution order in *Implementation* mirrors the dependency graph layers from [decision-path](../decision-path/SKILL.md). Independent workstreams must be honestly represented as parallel tracks rather than bent into an artificial causal chain.
3. **Explicit Domino Checks during Back-Transfer:** Never record a user correction in isolation without verifying whether dependent nodes in the graph are invalidated or impacted.
4. **No Automatic Co-Booking upon Partial Corrections:** Only explicit overall sign-off books unaltered items. For every partial correction, all untouched items remain strictly open until the revised picture is approved or items are individually confirmed.
5. **Exclusive Write Path via Phase 4:** `decision-draw` possesses no native write mechanism. All ledger and ticket bookings proceed strictly via [decision-briefing](../decision-briefing/SKILL.md) Phase 4.
6. **Adhere to Ledger Rules:** All bookings must comply with register contracts (no ID renumbering, canonical booking codes, canonical target `DECIDED-AND-DONE.md`).
7. **User-Facing Text Without Technical Numbers and Codes:** Visible prose for humans contains no IDs, codes, paths or ticket numbers. Every item is phrased plainly; all identifiers go into the appendix table or, in the short form, stay in the background.
8. **Short Form Is the Default:** Without an explicit request, no concept, interplay, implementation or appendix sections. Rules 1 and 2 apply only to the detailed version.

---

## Session Provenance

When a decision draw is stored as a persistent concept artifact, it concludes with:

`session: <session-id> | <agent>@<host> | YYYY-MM-DD`

- Source priority: Explicit runtime/CLI argument, then authoritative provider environment or hook, otherwise `unknown`.
- Subagents inherit their parent session ID.
- Routine chat outputs do not receive a provenance stamp.

---

## Configuration & Templates (`draw-config.json`, `templates/`)

Viewer colors and geometry, form field limits, image size bounds, and local save-server thresholds are externalized in [draw-config.json](draw-config.json) and loaded via [scripts/draw_config.py](scripts/draw_config.py) with self-healing fallback (`.corrupt.<ts>.bak` on repair). Replaceable Markdown and HTML templates live under `templates/` ([decision-draw-short.template.md](templates/decision-draw-short.template.md), [decision-draw-detailed.template.md](templates/decision-draw-detailed.template.md), [markdown_form_shell.template.html](templates/markdown_form_shell.template.html)).

## Changelog


### 1.6.0 (2026-11-27)
- Externalized viewer, form, and server parameters into `draw-config.json` with self-healing loader (`scripts/draw_config.py`), extracted output templates into `templates/`, and added `tests/test_decision_draw.py`.

### 1.5.0 (2026-11-15)
- Save the form without a folder dialog: `scripts/formular/serve_form.py` (local save service on 127.0.0.1, standard library only) opens the form in the user's normal Edge and writes the answer itself; opening and saving instructions are in the form section, the fallback without Python stays (download links, text, folder dialog last).
### 1.4.0 (2026-11-14)
- Short form as the default (user instruction 2026-11-14: "give me all decisions written out in their recommended form"): intro line, numbered list with one or two sentences per decision in result form, sign-off line. The eight-part layout is now called "Detailed Version" and is used only on explicit request. Reason: a draw covering eight audit decisions came out so long under the mandatory layout that the user rejected it as bloated.
- `description` starts with the trigger and names the short form; new example (club website as short form); style rules 2 and 4, the boundaries table and practical rule 8 adjusted accordingly (practical rule 7 added for DE/EN parity). Back-transfer and form rules unchanged.

### 1.3.0 (2026-11-09)
- Image modes for the form template (`build_form.py`, `form.schema.json`, `formular.js`, `formular.css`): `serie` (default, 1–12 images), `polaroid` (2–12 cards with letters A, B, C... matching options, selectable by click or keypress) and `swipe` (1–60 images sequentially as a deck with yes/no/question and mandatory summary confirmation for bulk reviews).
- Avatar prediction: Badge is displayed only after a choice has been made (avoiding cognitive anchoring).
- Identifier badge in card header: Descriptive plain-text title in `<legend>` first, technical abbreviation discreetly aligned to the right.
- `make_fixtures.py` repaired for Rule-9 save area (waits for `#save-links a` and reads blob contents).
- Full DE/EN parity with `SKILL.md` established (including the 8-part structure with technical appendix table and the style rule for human-friendly plain texts).

### 1.2.0 (2026-11-07)
- Template instead of a document generator: `scripts/formular/build_form.py <data.json>` with `formular.html`, `form.schema.json` and `example_form.json`. Post template with length limits (errors, no silent truncation) and mandatory fields cost/effort, risk/reversibility, deadline, consequence of "no"; the choice "question / more info needed" (answer schema extended by `state: question` and `counts.questions`); optional `bilder[]` embedded as `data:` URIs. The former generator is `build_from_markdown.py` (migration example); the rule 9 tests run as a shared mixin on both.
- Rule 9 "saving never depends on a dialog" (incident of 2026-11-07: after the folder dialog was aborted the form offered nothing more): the reference form now has download links per file (nothing starts by itself), text to copy, "save draft", honest success and error messages and no `startIn`; tests `HeadlessSave` (headless, simulated failures) and `SaveArea`.
- Added the build guide "Decision document as a form" with the reference implementation `scripts/formular/` and the mandatory rules from the incident of 2026-11-07; added the status note for the Tk viewer (not accepted natively).

### 1.1.0 (2026-09-18)
- Style rule for user-friendly decision texts established (user instruction 2026-09-13):
  - No technical codes, ticket/D-numbers, paths, or telemetry in visible text.
  - 2–4 sentences of everyday language in first person (Situation, "I do...", Fallback) per item.
  - Descriptive plain-text titles for identification and sign-off.
  - Technical mapping (codes, ticket IDs, register states) strictly moved to concluding appendix table (Section 8).

### 1.0.1 (2026-09-13)
- Rework following independent review:
  - Hardened back-transfer contract: No automatic co-booking on partial corrections; untouched items remain strictly open until overall sign-off.
  - Introduced mandatory 4-column back-transfer table (Original Correction, Affected Keys, Domino Status, Open Ambiguities).
  - Demonstrated multi-hit feedback in example (one user statement moving `SZ-A` and `LA-A` simultaneously).
  - Established exclusive write path via `decision-briefing` Phase 4 in both contract and example.
  - Eliminated unsubstantiated causal chain in example: Independent items honestly mapped into four parallel workstreams (Approach a).
  - Clarified distinction with `decision-shot` based on output format (structured discrete blocks with pro/con vs. cohesive target picture with overall sign-off).

### 1.0.0 (2026-09-13)
- Initial release based on a user order.
- Mandatory structure (bundle, concept, interplay, implementation, boundaries, sign-off, back-transfer).
- Bundling logic based on `decision-path` and back-transfer bridge to `decision-briefing` Phase 4.
