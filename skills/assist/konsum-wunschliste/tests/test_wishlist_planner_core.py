# -*- coding: utf-8 -*-
"""Unit tests for the data-free consumer wishlist calculation core."""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

import pytest

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from wishlist_planner_core import (  # noqa: E402
    REVIEW_QUESTION_DE,
    WishItem,
    calculate_post_5th_headroom_cents,
    compare_savings_vs_credit,
    default_cooling_off_days,
    evaluate_cooling_off,
    prioritize_wishes,
)


def test_default_cooling_off_days_thresholds() -> None:
    assert default_cooling_off_days(0) == 7
    assert default_cooling_off_days(9_999) == 7
    assert default_cooling_off_days(10_000) == 14
    assert default_cooling_off_days(50_000) == 14
    assert default_cooling_off_days(50_001) == 30


def test_evaluate_cooling_off_before_and_on_review_date() -> None:
    item = WishItem(
        title="Ergonomische Tastatur",
        price_cents=18_000,
        created_at="2026-12-01",
        priority=4,
    )
    assert item.cooling_off_days == 14
    assert item.review_at == "2026-12-15"

    early = evaluate_cooling_off(item, today=date(2026, 12, 10))
    assert early["status"] == "cooling_off"
    assert early["review_due"] is False
    assert early["days_remaining"] == 5
    assert early["question"] is None

    due = evaluate_cooling_off(item, today=date(2026, 12, 15))
    assert due["status"] == "review_due"
    assert due["review_due"] is True
    assert due["days_remaining"] == 0
    assert due["question"] == REVIEW_QUESTION_DE


def test_post_5th_headroom_clamps_deficit_to_zero() -> None:
    surplus = calculate_post_5th_headroom_cents(
        balance_cents=250_000,
        fixed_costs_cents=110_000,
        subscriptions_cents=15_000,
        credit_installments_cents=20_000,
        irregular_reserve_cents=25_000,
        safety_buffer_cents=50_000,
    )
    assert surplus == 30_000

    deficit = calculate_post_5th_headroom_cents(
        balance_cents=100_000,
        fixed_costs_cents=90_000,
        subscriptions_cents=10_000,
        credit_installments_cents=10_000,
        irregular_reserve_cents=5_000,
        safety_buffer_cents=10_000,
    )
    assert deficit == 0


def test_compare_savings_vs_credit_integer_cents() -> None:
    result = compare_savings_vs_credit(
        price_cents=120_000,
        saved_cents=20_000,
        monthly_rate_cents=10_000,
        apr_bps=1190,
        start_date=date(2026, 12, 2),
    )
    assert result["remaining_cents"] == 100_000
    assert result["months_to_goal"] == 10
    assert result["target_date"] == "2027-10-02"
    assert result["saving_total_cents"] == 120_000
    assert result["interest_saved_cents"] > 0
    assert result["credit_total_cents"] == 120_000 + result["interest_saved_cents"]
    assert result["feasible"] is True


def test_prioritize_wishes_snowball_skips_unapproved() -> None:
    items = [
        WishItem(
            wish_id=1,
            title="Noch in Abkuehlung",
            price_cents=30_000,
            created_at="2026-12-01",
            priority=5,
            status="cooling_off",
        ),
        WishItem(
            wish_id=2,
            title="Monitor Arm",
            price_cents=15_000,
            saved_cents=5_000,
            created_at="2026-11-01",
            priority=5,
            status="approved",
        ),
        WishItem(
            wish_id=3,
            title="Werkzeugkoffer",
            price_cents=40_000,
            saved_cents=0,
            created_at="2026-11-15",
            priority=3,
            status="saving",
        ),
    ]
    plan = prioritize_wishes(items, available_headroom_cents=25_000, today="2026-12-02")
    assert [entry["title"] for entry in plan] == ["Monitor Arm", "Werkzeugkoffer"]
    assert plan[0]["allocated_monthly_cents"] == 10_000
    assert plan[1]["allocated_monthly_cents"] == 15_000
    assert plan[0]["months_to_goal"] == 1
    assert plan[1]["months_to_goal"] == 3


def test_validation_rejects_negative_or_invalid_inputs() -> None:
    with pytest.raises(ValueError):
        WishItem(title="", price_cents=1000, created_at="2026-12-02")
    with pytest.raises(ValueError):
        WishItem(title="Bad Prio", price_cents=1000, created_at="2026-12-02", priority=6)
    with pytest.raises(ValueError):
        default_cooling_off_days(-1)
