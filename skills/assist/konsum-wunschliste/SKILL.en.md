---
name: konsum-wunschliste
version: 1.0.0
type: assist
author: open-bricks contributors
created: 2026-12-02
updated: 2026-12-02
description: "Use when planning one-off consumer wishes without small loans, applying a cooling-off period, checking post-5th monthly budget headroom, and prioritizing savings goals (e.g. 'plan a wishlist', 'apply cooling-off period', 'compare saving vs. installment loan', /konsum-wunschliste). Do NOT use for recurring household stock (use assist/hauslagerist-reader) or chore schedules (use assist/haushalt-manager)."
standalone: true
anthropic_compatible: true
bach_compatible: false
bach_origin: false
category: assist
tags: [wishlist, savings, cooling-off, budget, household, zero-debt]
language: en
status: stable
dependencies:
  tools: []
  services: []
  protocols: []
  python: []
provenance:
  origin: public-neutral
  origin_license: MIT
  notes: Data-free public calculation core and workflow; local persistence belongs in private host adapters.
---

> **English** — Official English version of `konsum-wunschliste`. Canonical German version: [DE](SKILL.md)

# Consumer Wishlist & Savings Goal Planner

## Purpose

Avoid financing one-off, deferrable consumer purchases through installment plans or small loans. Instead, guide every wish through four structured steps:

1. **Capture & Cool Off:** Price-tiered cooling-off period (`< 100 EUR` = 7 days, `100–500 EUR` = 14 days, `> 500 EUR` = 30 days).
2. **Reflection Check:** Once `review_at` is reached, surface the explicit prompt: *"Willst du es immer noch?"* (*Do you still want it?*) — approve, postpone, or discard.
3. **Headroom Check (Post-5th Liquidity):** Compute free monthly surplus after early-month fixed costs, subscriptions, active installments, irregular-cost reserves, and a safety buffer.
4. **Targeted Saving & Snowball Priority:** Calculate months to goal, target date, and avoided credit interest (`interest_saved_cents`), allocating surplus deterministically across approved wishes.

## Scope Boundary vs. Household Inventory

- **Recurring consumables** (groceries, supplies, reorder thresholds): belong in `assist/hauslagerist-reader` or `assist/haushalt-manager`.
- **One-off consumer items** (deferrable hardware, tools, furnishings with cooling-off and savings goals): belong in `konsum-wunschliste`.

## Data-Free Calculation Core (Python Stdlib)

The module `scripts/wishlist_planner_core.py` operates purely on passed integer-cent inputs (`price_cents`, `saved_cents`, `monthly_rate_cents`, `credit_alt_apr_bps`):

- `default_cooling_off_days(price_cents)` — default waiting window (7 / 14 / 30 days)
- `evaluate_cooling_off(item, today)` — transitions due wishes to `review_due`
- `calculate_post_5th_headroom_cents(...)` — computes non-negative monthly surplus after fixed obligations
- `compare_savings_vs_credit(price_cents, saved_cents, monthly_rate_cents, apr_bps=1190)` — compares targeted saving against an installment loan and reports `interest_saved_cents`
- `prioritize_wishes(items, available_headroom_cents, today)` — deterministic snowball allocation

## Public Core and Private Extensions

This public skill contains only the transferable method and data-free calculation core. Personal balances, local wishlist databases, and host paths belong strictly in private host adapters outside this public repository.

## Limits and Privacy

- Never stores personal account or wishlist data inside the skill directory.
- Zero network egress; does not constitute financial or legal advice.

## Changelog

### 1.0.0 (2026-12-02)

- Initial public release with data-free integer-cent calculation core (`scripts/wishlist_planner_core.py`) and unit tests.
