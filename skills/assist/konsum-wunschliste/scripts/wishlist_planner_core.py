# -*- coding: utf-8 -*-
# SPDX-License-Identifier: MIT
"""Data-free consumer wishlist planning and savings-vs-credit math core.

Pure Python standard library module using integer cents so currency math
never suffers floating-point rounding drift. Contains no user data, network
calls, or private file paths.
"""
from __future__ import annotations

import calendar
import math
from dataclasses import dataclass, replace
from datetime import date, timedelta
from typing import Any

VALID_WISH_STATUSES = (
    "cooling_off",
    "review_due",
    "approved",
    "saving",
    "funded",
    "discarded",
)

REVIEW_QUESTION_DE = "Willst du es immer noch?"


def _coerce_date(value: date | str | None, *, fallback: date | None = None) -> date:
    if value is None:
        return fallback if fallback is not None else date.today()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        return date.fromisoformat(value.strip()[:10])
    raise TypeError(f"Expected date or ISO string, got {type(value).__name__}")


def _add_months(start: date, months: int) -> date:
    if months <= 0:
        return start
    zero_based_month = (start.month - 1) + months
    year = start.year + zero_based_month // 12
    month = (zero_based_month % 12) + 1
    last_day = calendar.monthrange(year, month)[1]
    return date(year, month, min(start.day, last_day))


def default_cooling_off_days(price_cents: int) -> int:
    """Return default cooling-off duration in days by price threshold.

    - < 100 EUR (< 10_000 cents): 7 days
    - 100..500 EUR (<= 50_000 cents): 14 days
    - > 500 EUR (> 50_000 cents): 30 days
    """
    if price_cents < 0:
        raise ValueError("price_cents must be >= 0")
    if price_cents < 10_000:
        return 7
    if price_cents <= 50_000:
        return 14
    return 30


@dataclass(frozen=True)
class WishItem:
    """Immutable value object representing a single deferred consumer wish."""

    title: str
    price_cents: int
    saved_cents: int = 0
    created_at: date | str = ""
    cooling_off_days: int | None = None
    review_at: date | str | None = None
    priority: int = 3
    status: str = "cooling_off"
    monthly_rate_cents: int = 0
    credit_alt_apr_bps: int = 1190
    category: str = ""
    rationale: str = ""
    wish_id: str | int | None = None

    def __post_init__(self) -> None:
        if not str(self.title or "").strip():
            raise ValueError("title must not be empty")
        if self.price_cents < 0:
            raise ValueError("price_cents must be >= 0")
        if self.saved_cents < 0:
            raise ValueError("saved_cents must be >= 0")
        if not 1 <= int(self.priority) <= 5:
            raise ValueError("priority must be between 1 and 5")
        if self.status not in VALID_WISH_STATUSES:
            raise ValueError(f"Unsupported wish status: {self.status}")
        if self.monthly_rate_cents < 0:
            raise ValueError("monthly_rate_cents must be >= 0")
        if self.credit_alt_apr_bps < 0:
            raise ValueError("credit_alt_apr_bps must be >= 0")

        created = _coerce_date(self.created_at if self.created_at != "" else None)
        days = (
            default_cooling_off_days(self.price_cents)
            if self.cooling_off_days is None
            else int(self.cooling_off_days)
        )
        if days < 0:
            raise ValueError("cooling_off_days must be >= 0")
        review = (
            created + timedelta(days=days)
            if self.review_at is None
            else _coerce_date(self.review_at)
        )
        object.__setattr__(self, "created_at", created.isoformat())
        object.__setattr__(self, "cooling_off_days", days)
        object.__setattr__(self, "review_at", review.isoformat())
        object.__setattr__(self, "priority", int(self.priority))
        object.__setattr__(self, "price_cents", int(self.price_cents))
        object.__setattr__(self, "saved_cents", int(self.saved_cents))
        object.__setattr__(self, "monthly_rate_cents", int(self.monthly_rate_cents))
        object.__setattr__(self, "credit_alt_apr_bps", int(self.credit_alt_apr_bps))

    @property
    def remaining_cents(self) -> int:
        return max(0, self.price_cents - self.saved_cents)


def evaluate_cooling_off(item: WishItem, today: date | str | None = None) -> dict[str, Any]:
    """Evaluate whether a wish has completed its cooling-off period.

    Transitions ``cooling_off`` items to ``review_due`` once ``today >= review_at``
    and attaches the explicit reflection prompt ``"Willst du es immer noch?"``.
    """
    today_date = _coerce_date(today)
    review_date = _coerce_date(item.review_at)
    days_remaining = max(0, (review_date - today_date).days)

    next_status = item.status
    question: str | None = None
    review_due = False

    if item.status == "cooling_off" and today_date >= review_date:
        next_status = "review_due"
        review_due = True
        question = REVIEW_QUESTION_DE
    elif item.status == "review_due":
        review_due = True
        question = REVIEW_QUESTION_DE

    updated_item = replace(item, status=next_status)
    return {
        "item": updated_item,
        "previous_status": item.status,
        "status": next_status,
        "review_at": review_date.isoformat(),
        "days_remaining": days_remaining,
        "review_due": review_due,
        "question": question,
    }


def calculate_post_5th_headroom_cents(
    balance_cents: int,
    fixed_costs_cents: int,
    subscriptions_cents: int,
    credit_installments_cents: int,
    irregular_reserve_cents: int,
    safety_buffer_cents: int,
) -> int:
    """Compute available monthly saving headroom after post-5th obligations.

    Returns 0 when obligations and safety buffer exceed the current balance,
    ensuring only genuine positive surplus funds consumer wishlists.
    """
    values = (
        fixed_costs_cents,
        subscriptions_cents,
        credit_installments_cents,
        irregular_reserve_cents,
        safety_buffer_cents,
    )
    if any(v < 0 for v in values):
        raise ValueError("Cost, reserve, and safety buffer amounts must be >= 0")

    surplus = (
        int(balance_cents)
        - int(fixed_costs_cents)
        - int(subscriptions_cents)
        - int(credit_installments_cents)
        - int(irregular_reserve_cents)
        - int(safety_buffer_cents)
    )
    return max(0, surplus)


def compare_savings_vs_credit(
    price_cents: int,
    saved_cents: int,
    monthly_rate_cents: int,
    apr_bps: int = 1190,
    *,
    start_date: date | str | None = None,
) -> dict[str, Any]:
    """Compare targeted saving against an installment loan over the same horizon.

    Uses integer cents and standard annuity compounding for the alternative loan
    so ``interest_saved_cents`` equals the interest avoided by saving first.
    """
    if price_cents < 0 or saved_cents < 0 or monthly_rate_cents < 0 or apr_bps < 0:
        raise ValueError("Amounts, monthly rate, and APR bps must be >= 0")

    base_date = _coerce_date(start_date)
    remaining_cents = max(0, int(price_cents) - int(saved_cents))

    if remaining_cents == 0:
        return {
            "price_cents": int(price_cents),
            "saved_cents": int(saved_cents),
            "remaining_cents": 0,
            "monthly_rate_cents": int(monthly_rate_cents),
            "apr_bps": int(apr_bps),
            "months_to_goal": 0,
            "target_date": base_date.isoformat(),
            "saving_total_cents": int(price_cents),
            "credit_total_cents": int(price_cents),
            "interest_saved_cents": 0,
            "monthly_credit_payment_cents": 0,
            "feasible": True,
        }

    if monthly_rate_cents == 0:
        return {
            "price_cents": int(price_cents),
            "saved_cents": int(saved_cents),
            "remaining_cents": remaining_cents,
            "monthly_rate_cents": 0,
            "apr_bps": int(apr_bps),
            "months_to_goal": None,
            "target_date": None,
            "saving_total_cents": int(price_cents),
            "credit_total_cents": None,
            "interest_saved_cents": 0,
            "monthly_credit_payment_cents": None,
            "feasible": False,
        }

    months = math.ceil(remaining_cents / monthly_rate_cents)
    target_date = _add_months(base_date, months).isoformat()
    monthly_rate_float = (apr_bps / 10_000.0) / 12.0

    if monthly_rate_float == 0.0:
        credit_repayment_total = remaining_cents
    elif months == 1:
        credit_repayment_total = round(remaining_cents * (1.0 + monthly_rate_float))
    else:
        annuity = (
            remaining_cents
            * monthly_rate_float
            / (1.0 - math.pow(1.0 + monthly_rate_float, -months))
        )
        credit_repayment_total = max(remaining_cents, round(annuity * months))

    interest_saved_cents = max(0, credit_repayment_total - remaining_cents)
    credit_total_cents = int(saved_cents) + credit_repayment_total
    monthly_credit_payment_cents = math.ceil(credit_repayment_total / months)

    return {
        "price_cents": int(price_cents),
        "saved_cents": int(saved_cents),
        "remaining_cents": remaining_cents,
        "monthly_rate_cents": int(monthly_rate_cents),
        "apr_bps": int(apr_bps),
        "months_to_goal": months,
        "target_date": target_date,
        "saving_total_cents": int(price_cents),
        "credit_total_cents": credit_total_cents,
        "interest_saved_cents": interest_saved_cents,
        "monthly_credit_payment_cents": monthly_credit_payment_cents,
        "feasible": True,
    }


def prioritize_wishes(
    items: list[WishItem],
    available_headroom_cents: int,
    today: date | str | None = None,
) -> list[dict[str, Any]]:
    """Deterministically rank approved/saving wishes and allocate headroom (snowball).

    Ranking combines:
    1. ``priority`` (5 highest .. 1 lowest),
    2. waiting time in days since ``created_at``,
    3. affordability ratio (remaining amount relative to headroom).

    Only ``approved`` and ``saving`` wishes with remaining balance > 0 receive
    monthly headroom allocations; items in ``cooling_off`` or ``review_due`` wait
    until explicitly approved.
    """
    today_date = _coerce_date(today)
    remaining_headroom = max(0, int(available_headroom_cents))
    headroom_base = max(1, remaining_headroom)

    candidates: list[tuple[tuple[Any, ...], WishItem, int]] = []
    for item in items:
        evaluated = evaluate_cooling_off(item, today_date)["item"]
        if evaluated.status not in ("approved", "saving"):
            continue
        if evaluated.remaining_cents <= 0:
            continue
        created_date = _coerce_date(evaluated.created_at)
        wait_days = max(0, (today_date - created_date).days)
        affordability_ratio = evaluated.remaining_cents / headroom_base
        # Higher score is better: priority weight + wait bonus - cost burden.
        score = round(
            evaluated.priority * 100.0
            + min(wait_days, 365) * 0.5
            - min(affordability_ratio, 50.0) * 2.0,
            4,
        )
        sort_key = (
            -score,
            -evaluated.priority,
            -wait_days,
            evaluated.remaining_cents,
            evaluated.created_at,
            evaluated.title.casefold(),
        )
        candidates.append((sort_key, evaluated, wait_days))

    candidates.sort(key=lambda entry: entry[0])

    plan: list[dict[str, Any]] = []
    for rank, (sort_key, item, wait_days) in enumerate(candidates, start=1):
        score = round(-sort_key[0], 4)
        desired_cap = (
            min(item.remaining_cents, item.monthly_rate_cents)
            if item.monthly_rate_cents > 0
            else item.remaining_cents
        )
        allocated = min(remaining_headroom, desired_cap)
        remaining_headroom -= allocated

        effective_rate = allocated if allocated > 0 else item.monthly_rate_cents
        comparison = compare_savings_vs_credit(
            item.price_cents,
            item.saved_cents,
            effective_rate,
            apr_bps=item.credit_alt_apr_bps,
            start_date=today_date,
        )
        plan.append(
            {
                "rank": rank,
                "wish_id": item.wish_id,
                "title": item.title,
                "status": item.status,
                "priority": item.priority,
                "wait_days": wait_days,
                "score": score,
                "price_cents": item.price_cents,
                "saved_cents": item.saved_cents,
                "remaining_cents": item.remaining_cents,
                "allocated_monthly_cents": allocated,
                "months_to_goal": comparison["months_to_goal"],
                "target_date": comparison["target_date"],
                "interest_saved_cents": comparison["interest_saved_cents"],
            }
        )
    return plan
