---
name: semantic-persona-routing
version: 1.1.0
type: skill
author: Lukas Geiger + OpenAI
created: 2026-07-28
updated: 2026-09-03
description: >
  Builds and uses a provider-neutral semantic routing graph from personas,
  coordinating roles, experts and live skill endpoints. Use when an LLM should
  route a request through boss-role to expert to skill, extract a portable
  persona router from an existing agent system, combine a semantic domain map
  with a lexical skill registry, or expose missing role-to-skill ports instead
  of silently falling back. Triggers on semantic persona routing, persona
  umbrella, role router, boss-agent expert skill routing, agent-role export, or
  requests to make personas reusable across LLM providers.
standalone: true
anthropic_compatible: true
bach_compatible: true
bach_origin: false
category: infrastructure
tags: [persona, persona-authoring, semantic-routing, agents, experts, skills, umbrella, provider-neutral]
language: en
status: active
dependencies:
  tools: []
  services: []
  protocols: []
  python: []
provenance:
  origin: "custom"
  origin_path: null
  origin_version: null
  origin_repo: "github.com/open201miles/skills"
  last_sync_from_origin: null
  last_sync_to_origin: null
  local_changes_since_sync: false
---

<img src="banner.png" width="100%" alt="semantic-persona-routing banner">

> **English** — Official English version of `semantic-persona-routing`.

# Semantic Persona Routing

Route by capability first and apply personality second. Build a portable map that
keeps semantic role choice, deterministic endpoint lookup and provider-specific
loading separate.

## Routing model

```text
request
  -> semantic domain/coordinator role
  -> expert capability
  -> explicit or live-resolved skill endpoint
  -> optional persona overlay
  -> provider adapter loads and executes
```

A persona controls communication style, priorities and interaction patterns. It
does not grant tools, permissions or subject-matter capability. A role coordinates;
an expert narrows the domain; a skill is the executable endpoint.

## Build the routing map

Use explicit metadata as authority and lexical similarity only as a candidate:

```bash
python scripts/build_routing_map.py \
  --roles-dir path/to/roles \
  --personas-dir path/to/personas \
  --skills-dir path/to/skills \
  --out routing-map.json
```

The builder understands common `SKILL.md` fields such as `type`,
`orchestrates.experts`, `parent_agents`, `skills`, descriptions and provenance.
It produces a runtime map without requiring the source system to be installed.
Read [routing-map-schema.md](references/routing-map-schema.md) before extending the
format.

Each exported skill ID is unique. When multiple source files declare the same
stable ID, the builder selects the lexicographically first relative source path
deterministically and records a `duplicate-skill-id` issue; it never emits two
skill entries with the same ID. Declared expert and persona skill references are
normalized to a clean ID only when that ID exists in the exported registry.
Malformed, unknown, and normalized references stay visible in `issues`; unknown
or invalid references never become endpoints or persona compatibility links.

Do not automatically promote `candidate_skills`. Confirm them against a live skill
resolver or source metadata first.

## Create and store personas

The core builds maps; it never invents personas. To use your own, keep them
**next to the skill** and rebuild the map:

```text
semantic-persona-routing/
  personas/<persona-id>.md          # one file per persona
  roles/<role>/SKILL.md             # coordinating roles and experts
  routing-map.json                  # generated map
  config.json                       # host-local, never published
```

The builder reads roles only from `SKILL.md` files and personas from any Markdown
file with frontmatter. Copy
[templates/persona.template.md](templates/persona.template.md) to
`personas/<persona-id>.md` and fill in the contract:

| Field | Meaning |
|---|---|
| `name`, `type: persona` | stable persona id and type |
| `persona.display_name`, `short_name`, `gender`, `role`, `default_prompt` | display name, short name, form of address, one-sentence role, the provider's invocation sentence |
| `parent_agents` | coordinating roles the persona belongs to |
| `skills` | **skill names, never paths** — only these resolve to endpoints |
| `optional_skills` | host-bound skills; when missing they stay a visible `GAP` |

A persona never grants tools or permissions and never overrides safety rules,
locks or user decisions; it is an overlay on top of role and skills.

**Paths:** the skill names no host paths. `config.example.json` shows the
pattern (`ellmos.skill-config.v1`, `einstellungen.paths` with placeholders such as
`<HOME>/<ONEDRIVE>/<TOPICS>`); the host-local copy is `config.json`, preserved on
deploy and never committed.

**Clean catalog:** a skill library with archives or reference copies produces
many `duplicate-skill-id` issues. `--skills-layout catalog` accepts only
`<category>/<name>/SKILL.md` and skips underscore-prefixed directories
(`_archive`, `_reference`, `_templates`):

```bash
python scripts/build_routing_map.py \
  --roles-dir roles --personas-dir personas \
  --skills-dir path/to/skills --skills-layout catalog \
  --out routing-map.json
```

## Route a request

### 0. Offer the personas that exist

When personas live next to the skill (`personas/`), list them on invocation
with display name, role and skills and route to the matching one; if the
request names no persona, pick it in step 4. The route receipt format stays
unchanged.

### 1. Select the coordinator role semantically

Compare the request with role names, descriptions and use cases. Prefer the
narrowest role that can coordinate the whole request. Keep multiple candidates
visible when confidence is low; ask the user only when the choice materially
changes the result.

### 2. Select an expert within the role

Use only experts connected to the chosen coordinator unless the request clearly
spans roles. A direct expert request may skip the coordinator for execution, but
retain the coordinator link in the route explanation.

### 3. Resolve executable endpoints

Resolve in this order:

1. `endpoint_skills` from explicit source metadata or exact provenance;
2. a current external skill resolver or local skill finder;
3. verified `candidate_skills`;
4. visible `GAP` when no endpoint exists.

Never route to an expert name as though it were an installed skill. A missing
endpoint is a porting gap, not permission to fabricate one.

Read [endpoint-resolution.md](references/endpoint-resolution.md) when connecting a
live registry, lexical finder or provider-specific skill loader.

### 4. Apply the persona overlay

Choose a persona attached to the selected role or expert. If several personas fit,
prefer one whose declared limits and style match the task. Apply no persona when
none is explicitly connected.

Persona instructions cannot override safety rules, locks, user decisions,
professional boundaries or tool permissions.

### 5. Load and execute

Use the provider's native skill/agent loading mechanism. Load the selected live
skill instructions before execution. Keep the router lean; execution belongs to
the worker or current agent with the resolved skills loaded.

## Route receipt

Return or record:

```text
ROLE: <coordinator or direct>
EXPERT: <expert or n/a>
SKILLS: <verified live endpoints>
PERSONA: <overlay or none>
RESOLUTION: explicit | provenance | live-resolver | verified-candidate | GAP
CONFIDENCE: high | medium | low
WHY: <one short reason>
GAPS: <missing endpoints or stale-map warnings>
```

Rebuild the map when source roles or skill inventory change. A live resolver may
supersede a stale map for endpoint availability, but it must not silently rewrite
the semantic role taxonomy.

## Example

Request: "Organize my receipts and prepare the tax-year overview."

The router selects an office coordinator, then the tax expert, resolves the
installed tax skill, and finally applies an explicitly linked meticulous tax
persona. If the tax expert exists but no portable tax skill is installed, report
`GAP` and continue only through an explicitly configured fallback.

## Changelog

### 1.1.0 (2026-09-03)

- Create and store personas: storage convention next to the skill, frontmatter
  contract, neutral `templates/persona.template.md`, path convention with
  `config.example.json`, invocation behaviour (offer existing personas) and
  `--skills-layout catalog` against duplicate skill ids from archive and
  reference copies.

### 1.0.0 (2026-07-28)

- Extracted the provider-neutral role/expert/skill chain from a proven domain
  router pattern and added portable map generation with visible endpoint gaps.