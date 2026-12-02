---
name: idea-mining
language: en
description: "Use when a hard problem has been stuck for a while and the user wants new approaches checked against what was already tried, with one pursued to the end: research questions, proofs, stubborn architecture or design blockages, innovation rounds ('we keep going in circles', 'stuck for weeks', 'mine new approaches', 'do not repeat dead ends', /idea-mining). Fills IDEENSPEICHER.md via ten mining techniques (incl. cross-model shadow projection, prior inversion, and wish-tool specification), filters against project docs, executes one idea, and documents failures. For mathematical or physics proof problems, automatically invoke deep-idea-search alongside this workflow; for multiple competing proof routes, pair with navigate-proof-routes. Do NOT use for quick unfiltered lists (brainstorm), choosing between given options (decide), diagnosing a concrete bug (think), or a plain analyse-ideate-decide chain (structured-thinking)."
---

<img src="banner.png" width="100%" alt="idea-mining banner">

> **English** — Official English version of `idea-mining`.


# Idea-Mining — Mine ideas, filter, execute one

## Automatic Domain Routing (check before Phase A!)

- **Mathematical, physical, or formal-scientific problem (proof, theorem, inequality, formal model)?** → **Automatically co-invoke `deep-idea-search`!** Its subfield thought experiment (expectation map, blind second-model shadow projection, prior inversion on lowest-ranked areas, high-high "bouquets", high-low bundles, and two-track blockage diagnosis with wish-object specification) extends Phase A and feeds the same `IDEENSPEICHER.md`.
- **Multiple competing proof or research routes to prioritize?** → **Pair with `navigate-proof-routes`** so each candidate gets a minimal falsification gate, a rank, and a jump condition before heavy investment.

## Overview & Purpose

When facing complex problems, ideation rarely fails due to a lack of ideas, but rather due to three things: ideas are not **recorded**, they are not checked against **what has already been tried** (leading to repeating the same dead ends), and none is consistently **pursued to completion**. This workflow strictly separates the three phases: first, mine divergently (without evaluation), then filter (against the project documentation), and finally explore ONE idea substantially.

Origin: distilled from a productive research-automation run on open mathematical problems; works equally well for architecture, design, and conceptual blockages.

## Phase A — Fill the Idea Storage (Divergent, Without Evaluation)

Write all findings into a file `IDEENSPEICHER.md` in the project folder (keywords + 2–3 sentences, note source/trigger). Go through the ten techniques sequentially — they target different association spaces, so for truly stuck problems, do not skip any (for minor blockages or tight time, a justified subset is sufficient, but at least one soft technique from 3–5 plus research, and technique 9 or 10 for stubborn blockages):

1. **Recognition:** Does this look familiar? Have I seen this structure before in a different context?
2. **Distant Discipline:** Is there a similar problem/formula in a distant discipline (Physics↔Economics, Biology↔Computer Science, …)? Where exactly lies the connection?
3. **Everyday Allegory:** Tell the problem in a nature-inspired allegory (waves, sand, current, growth …). Effective: have an **unbiased subagent** invent the allegory and then see where it leads — your own view is already deformed by the problem.
4. **Discomfort / Frog→Prince:** What bothers me about the current state, what do I find ugly? What would need to change for me to suddenly find it beautiful? Aesthetic discomfort often points to a poorly chosen representation.
5. **Fairy Tale Reframing:** Tell the problem as a fairy tale: Who is the hero, who are the villains, what dangers lurk, what could help the hero? Assigning roles forces a causal structure that remains invisible in formalism.
6. **Research:** Search web, domain databases, preprint servers, forums (Reddit/ResearchGate/GitHub) for new publications, scripts, approaches. Load relevant sources into a `_sources/` folder and read for innovations — remain critical of preprints.
7. **Sibling Projects:** Check related personal/internal projects for back-transferable solution ideas (sub-problems solved there, tools built there).
8. **Inventory Cross-Run:** Review your entire project inventory (pipeline) for approaches that could fit THIS problem.
9. **Expectation Inversion & Cross-Model Shadow Projection (Anti-Bias):** Estimate which fields are most likely to yield a solution — and ask the exact same question **blind** to a second model (preferably a **different provider**). Work on agreements and divergences (the shadow projection), and deliberately explore the **lowest-ranked fringe fields** as well as **high+low combinations** to break training-data priors and entrenched mainstream expectations. *(Fully elaborated for proofs in `deep-idea-search`.)*
10. **Wish-Tool Specification (Reverse Spec):** Distinguish whether a blockage stems from a *missing bridge* (→ reframing & fringe fields) or a *missing method*. For a method gap, state precisely: *What exact properties and criteria would the missing tool/concept need in order to break this blockage?* Then search the literature and web specifically for anything structurally similar (possibly under a different name).

## Phase B — Filter (Against What Has Been Tried)

Cross-check the idea storage against the project documentation: proof notes, decision logs, TODO/DONE, previous idea storages. **Eliminate what is documented as already tried and completed** — not what merely "sounds unlikely" (evaluation by attractiveness happens only in Phase C). Save surviving ideas to `IDEENSPEICHER_FILTERED.md`.

A prerequisite is well-maintained experiment documentation — if none exists, the first step is to create it (otherwise every future run will produce duplicate efforts).

## Phase C — Choose and Execute

1. Briefly explore one to three ideas from the filtrate (one paragraph each: what would be the first concrete step, what would be the sign of success?).
2. Choose **one** — the one with the strongest attraction. Attraction is a legitimate criterion here: for hard problems, only an idea you *want* to pursue will carry you through.
3. Carry the choice through to the end or at least substantially forward — do not jump to the next idea at the first obstacle (that would be Phase A behavior during Phase C). For multiple competing proof routes, rank candidates via `navigate-proof-routes` with minimal gates.

## Phase D — Document

- Enter findings into project documentation (proof note, decision log, ADR) — **including failures**, as they form the filter for the next run.
- Put open follow-up ideas back into `IDEENSPEICHER.md` or TODO.
- Short report: mined (count) | filtered (surviving) | explored | result | next step.

## Phase E — Seeding (Optional Outbound Transfer)

Technique 7 brings ideas IN from sibling projects — Phase E reverses the direction: If exploration yields something transferable (method, tool, solution pattern), briefly review your project inventory: Who would this help?

- **Seed selectively, do not scatter:** At most ~3 recipient projects directly provided with a concrete TODO entry (what to adopt, where it is located, why it fits); note further candidates only as a prioritized list in your own project.
- Reason for the limit: Broad scattering creates vague tasks in many projects that no one picks up — three precise seeds beat ten diffuse ones.

## As a Periodic Run

The workflow is well suited as a recurring automation for a fixed project (innovation round). For this, combine it with the rotation scaffolding (`rotation-check` skill): the registry prevents the same ideas from being "rediscovered" multiple times — the idea storage and experiment documentation act as the memory here.

## Example & Application

```text
Problem: A convergence proof has been stuck on an estimate for weeks.
Routing: Mathematical proof problem → automatically co-invoke deep-idea-search.

A) Mining → IDEENSPEICHER.md: e.g., (2) similar structure in queueing
   theory?; (3) Subagent allegory "sand trickles through finer and finer sieves" →
   idea: estimate step-by-step instead of globally; (6) 2026 preprint with new
   lemma, downloaded to _sources/; (9) blind shadow projection with a second
   provider + high-low bundle from deep-idea-search; (10) wish-tool spec for the
   missing bridge lemma → literature search.
B) Filter against BEWEISNOTIZ.md: "tighten global estimate" was tried twice
   and documented as discarded → removed. Survivors → IDEENSPEICHER_FILTERED.md.
C) Prime Choice: the sieve idea (strongest attraction) — carried through to a partial
   result (or gated via navigate-proof-routes when multiple routes compete).
D) BEWEISNOTIZ.md updated (including failures), short report.
```

## Red Flags

| Thought | Reality |
| --- | --- |
| "Techniques 3–5 are just playfulness" | The soft techniques provide the ideas that research cannot deliver — they address different association spaces. |
| "I evaluate while collecting" | Evaluation in Phase A kills divergent yield. Save first, filter later. |
| "The filter takes too long, I already remember" | Memory smooths over failed attempts — only documentation counts. |
| "The highest-ranked field is enough" | Training-data priors often mirror mainstream dead ends — deliberately include shadow projections and low-ranked fields. |
| "The idea is stuck, I'll take the next one" | In Phase C you carry through; jumping back to Phase A only with a documented reason. |

## Related Skills (Triangle Routing & Neighbors)

- `deep-idea-search` — **automatically co-invoke for mathematical/physics proof problems** (subfield thought experiment, cross-model shadow projection, prior inversion, bouquets, high+low bundles, wish-object specification).
- `navigate-proof-routes` — **pair when multiple competing proof/research routes exist** (waterline, minimal gates, No-Go classes, full reranking).
- `brainstorm` — broad creative methods (SCAMPER, Six Hats) without filter/exploration pipeline.
- `think` / `decide` — analysis and selection decision, usable within Phase C.
- `rotation-check` — scaffolding for periodic deployment.
- `swarm-operations` — unbiased subagents and cross-provider models for techniques 3, 9, and parallel exploration.

## Changelog

### 1.3.0 (2026-12-02)
- Added automatic domain routing: co-invoke `deep-idea-search` for mathematical/physics proof problems and pair with `navigate-proof-routes` when multiple proof routes compete.
- Extended Phase A with technique 9 (*Expectation Inversion & Cross-Model Shadow Projection*) and technique 10 (*Wish-Tool Specification*); updated Red Flags and Related Skills.

### 1.2.1 (2026-11-22)
- Fixed language notice.

### 1.2.0 (2026-11-06)
- Description rewritten with a clear trigger and delimitation (rule from docs/CONVENTIONS.md): situation of use, typical user phrases and the slash command first, neighbouring skills named in a Do NOT clause.

### 1.1.0 (2026-07-03)
- Phase E "Seeding": optional outbound transfer of transferable results to
  sibling projects (max. ~3 direct recipients) — integrated instead of a separate
  cross-project-transfer skill (deduplication decision).

### 1.0.0 (2026-07-03)
- Initial version. Abstracted from the Codex automation "ultra-deep-idea-search-single-project"
  (idea storage → filter → prime choice → exploration) and generalized to be user-neutral.
