"""Discount tier, exact discount rate, and Category x Discount interaction analysis."""

from typing import Any
import pandas as pd

from config import DISCOUNT_TIER_ORDER
from utils.helpers import aggregate_metrics


def analyze_by_discount_tier(df: pd.DataFrame) -> list[dict[str, Any]]:
    """Aggregate commercial metrics across ordered discount tiers."""
    rows = aggregate_metrics(df, "discount_tier", sort_by=None)
    order_map = {label: idx for idx, label in enumerate(DISCOUNT_TIER_ORDER)}
    return sorted(rows, key=lambda r: order_map.get(r["discount_tier"], 99))


def analyze_by_discount_rate(df: pd.DataFrame) -> list[dict[str, Any]]:
    """Aggregate commercial metrics across each exact observed discount rate."""
    rows = aggregate_metrics(df, "discount", sort_by="discount", ascending=True)
    for row in rows:
        row["discount_pct"] = round(float(row["discount"]) * 100.0, 1)
    return rows


def analyze_discount_by_category(df: pd.DataFrame) -> list[dict[str, Any]]:
    """Evaluate how discount tiers associate with profit across each product Category."""
    rows = aggregate_metrics(df, ["category", "discount_tier"], sort_by=None)
    order_map = {label: idx for idx, label in enumerate(DISCOUNT_TIER_ORDER)}
    return sorted(rows, key=lambda r: (r["category"], order_map.get(r["discount_tier"], 99)))

