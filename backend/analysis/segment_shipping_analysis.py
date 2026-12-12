"""Customer segment, ship mode, quantity, and multi-dimensional loss hotspot analysis."""

from typing import Any
import pandas as pd

from utils.helpers import aggregate_metrics


def analyze_by_segment(df: pd.DataFrame) -> list[dict[str, Any]]:
    """Aggregate commercial metrics grouped by customer Segment."""
    return aggregate_metrics(df, "segment", sort_by="total_sales", ascending=False)


def analyze_by_ship_mode(df: pd.DataFrame) -> list[dict[str, Any]]:
    """Aggregate commercial metrics grouped by Ship Mode."""
    return aggregate_metrics(df, "ship_mode", sort_by="transactions", ascending=False)


def analyze_by_quantity(df: pd.DataFrame) -> list[dict[str, Any]]:
    """Aggregate commercial metrics grouped by line-item Quantity."""
    return aggregate_metrics(df, "quantity", sort_by="quantity", ascending=True)


def analyze_loss_hotspots(df: pd.DataFrame, limit: int = 15) -> list[dict[str, Any]]:
    """Identify the largest net-loss combinations across Region, Sub-Category, and Discount Tier."""
    grouped = aggregate_metrics(
        df,
        ["region", "category", "sub_category", "discount_tier"],
        sort_by="total_profit",
        ascending=True,
    )
    return [row for row in grouped if row["total_profit"] < 0][:limit]

