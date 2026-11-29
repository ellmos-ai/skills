# Core-set functions & Topology Reference

## Contents

1. Compact (5-Task) and Full (10-Task) Governance Topology
2. Functions and Evidence Rules
3. 4-Tier Model Allocation & Dynamic Throttling Rules
4. 3-Line Prompt Header Standard
5. Hypothesis Catalogue
6. Five Safeguards
7. Visible Naming and Stable Identity

---

## 1. Compact and Full Topology

### The compact topology (6 scheduled tasks):

| Task | Functions |
|---|---|
| `automation-care.hygiene` | definition integrity, bindings, permissions and runtime health |
| `automation-care.prompt-quality` | prompt outcome review and reversible text improvement (3-line header standard) |
| `automation-care.scheduler-tuning` | frequency, probe-activation and load distribution |
| `automation-care.resources` | usage, capacity, prediction, dynamic 3-stage throttling |
| `automation-care.cross-system` | inventory exchange, coverage, deduplication and handback |
| `automation-care.3day-review` | every 3 days: concise host- & app-local review of own runs over the last 1–3 days (successes, unvarnished anomalies/problems, recommendations; requires high-tier reviewer model) |

### The full topology (11 specialized tasks):

| Task Identifier | Default Cadence | Model Tier | Core Responsibility |
|---|---|---|---|
| `antigravity-maintainer` | `35 1,13 * * *` | Tier 1b (Carbon Medium) | Definition completeness, DB vacuuming, orphaned file cleanup. |
| `antigravity-token-watcher` | `18 * * * *` | Tier 2 (Hydrogen High) | Live telemetry, SQLite sync, 7d/30d predictions, dynamic throttling. |
| `antigravity-permissioner` | `37 19 * * *` | Tier 1b (Carbon Medium) | Review least-required permissions, lock enforcement, path bounds. |
| `antigravity-sheduler-state-controller` | `26 5,17 * * *` | Tier 1b (Carbon Medium) | State control, probe-activations, defective task detection. |
| `antigravity-sheduled-task-sentiziser` | `27 2,14 * * *` | Tier 1b (Carbon Medium) | Workload-based cron cadence regulation (raise/lower frequency). |
| `antigravity-task-sheduler-burden-divisor` | `40 20 * * *` | Tier 1b (Carbon Medium) | Load distribution, peak staggering, collision avoidance. |
| `antigravity-sheduler-text-improver` | `30 6 * * *` | Tier 1b (Carbon Medium) | Prompt quality audits, misleading guidance correction (3-line header). |
| `antigravity-task-sync` | `50 10,22 * * *` | Tier 1b (Carbon Medium) | Bidirectional mirroring between active sidecars and reference catalog. |
| `antigravity-file-bond-corrector` | `57 23 * * *` | Tier 1b (Carbon Medium) | Path bindings, naming conventions (`NAMING-SYSTEM.md`), broken link repair. |
| `antigravity-kontext-and-workflow-loader-and-divider` | `2 * * * *` | Tier 1b (Carbon Medium) | Keyword index updates (`STICHWORTLISTE.json`), context & Letter-Hook loading. |
| `antigravity-3day-review` | `23 8 */3 * *` | **Tier 1a (Carbon High)** | Every 3 days: host- & app-local 1–3 day run overview (evidenced successes, unvarnished problems, 3–5 concrete recommendations; skips cleanly with `NO_WORK` if 0 runs). |

---

## 2. Functions and evidence

### Hygiene & Bindings
Check both directions: registered task without definition and definition without registration. Check missing schedule, dead target, foreign-host path, missing workspace permission and overdue run.

### Prompt quality & 3-Line Header
Sample tasks per run. Verify prompt adherence to the 3-line format (`[TITEL]`, `ZWECK:`, `AUFGABE:`). Compare declared outcome with actual artifacts and receipts.

### Frequency, Activation & Probe-Testing
Use observed workload, user priority and successful outcomes. Never disable warden/standby tasks merely because one run found no work. Test previously disabled tasks with high user priority **one at a time** (probe-activation) and decide state based on follow-up evidence.

### Load distribution & Staggering
Inventory every relevant scheduler before moving times. Avoid peak minute collisions (e.g. staggering across `:18`, `:26`, `:27`, `:30`, `:35`, `:37`, `:40`, `:50`, `:57`). Preserve required ordering between producer and reviewer tasks.

### Token Governance & Dynamic Throttling
Track measurements over time (`token_tracker.sqlite`).
- `Credit > 50%`: Full operation; restore any previously paused tasks and original models.
- `Credit < 20%`: Pause `LOW` priority automations (`LOW_CREDIT_THROTTLING_ACTIVE`).
- `Credit < 10%`: Critical throttling; leave only `HIGH` priority active and downgrade models to Flash (`CRITICAL_THROTTLING_ACTIVE`).
- `ANTIGRAVITY` core tasks are immune to deactivation.

---

## 3. Four-Tier Model Allocation & Thinking Principle

Select model and thinking level strictly by task difficulty — **when in doubt, choose one tier higher rather than too low** (avoid silent omissions and missed defects). `Gemini 3.8 Flash` is **forbidden for unattended automations** (allowed only for cost-saving under strict operator supervision with narrow gates and mandatory human/operator acceptance); replace any `3.8` or older Gemini models with `Gemini 4 Hydrogen` (or `Carbon` for complex tasks).

| Tier | Model (Antigravity / Gemini 4) | Codex / Claude Equivalent | Profile & Purpose |
|---|---|---|---|
| **Tier 3 (`light_worker`)** | `Gemini 4 Hydrogen (Low)` | `gpt-6-luna` (`medium`) / Haiku | Fast read-only observers, 2s minichecks, conflict-copy checks, umlaut/mermaid mechanics. |
| **Tier 2 (`worker`)** | `Gemini 4 Hydrogen (High)` | `gpt-6-luna` (`high`) / Sonnet | Standard software/Roblox dev, GitHub hygiene/marketing, BACH/Gardener, token telemetry. |
| **Tier 1b (`thinker_medium`)** | `Gemini 4 Carbon (Medium)` | `gpt-6.1-sol` (`medium`/`high`) / Opus | Governance, `<SYNC_DIR>`, publications, translations, community outreach, core self-care orchestration. |
| **Tier 1a (`thinker_reviewer`)** | `Gemini 4 Carbon (High)` | `gpt-6.1-sol` (`high`/`xhigh`) / Opus 5.5 | Deep science (`.RESEARCH`), proofs, peer reviews, security/architecture audits, `antigravity-3day-review`. |

---

## 4. Hypothesis catalogue

Classify a failure before changing anything:

| ID | Hypothesis | Allowed response |
|---|---|---|
| h1 | model does not fit task difficulty | propose or apply a supported model tier change |
| h2 | prompt is stale, misleading or lacks 3-line header | make one reversible prompt correction |
| h3 | required skill, tool or permission is missing | add the narrow capability or report the gap |
| h4 | required policy or local orientation is missing | add a verified boot pointer (`AUTOMATION_POLICY.md`), not copied policy sprawl |
| h5 | binding, path or scheduler registration is broken | repair only through the native surface with readback |
| h6 | guidance level does not fit the model | adjust structure and degree of freedom |
| h7 | a new evidenced cause exists | add it to the local catalogue with evidence |
| h8 | cause remains unknown | observe, narrow permissions or pause; do not guess |
| h9 | domain under-coverage or producer-consumer backlog drift in solo mode | raise cadence on harmonic grid (`:00,:07,:14,:20,:27,:35,:43,:51`) or probe-activate paused station and log in `automation-changes.log` |

---

## 5. Five safeguards

1. **Self-protection & Immunity**: Care tasks with `ANTIGRAVITY` in their name cannot disable themselves or each other, and cannot reduce their own cadence below `recovery_floor.minimum_core_runs_per_day`. A controlled pause remains possible only after an explicit user decision, a security gate or an evidenced emergency.
2. **Deletion protection**: Deleted tasks remain suppressed until the user reverses the decision.
3. **Effect check and rollback**: Every change has a before-state and follow-up.
4. **One change per run**: Preserve causal attribution.
5. **Fail-Closed on Locks**: Active user locks (e.g. `LOCK.user.buildweek-no-push.txt`) override all autonomous write operations.

---

## 7. Visible naming and stable identity

Each adapter profile supplies a non-sensitive `app_display_name`. The generated
visible title is always:

```text
<APP_DISPLAY_NAME> — <CARE_TITLE>
```

A Codex adapter therefore emits `CODEX — ...`; other providers use their own app
label. The stable IDs (`automation-care.*` in the generator, `antigravity-*` in
the native full topology above) do not change. Adapters reconcile by stable ID
and semantic role before considering legacy unprefixed titles, update one
matched task in place and block ambiguous matches. They never create a
replacement merely because the visible title differs.

The prefix helps humans recognize protected core tasks but does not confer
permissions and does not replace the recovery floor, deletion/suppression log,
rollback or native readback.
