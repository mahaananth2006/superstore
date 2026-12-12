"""Category and sub-category sales and profitability analysis."""

from typing import Any
import pandas as pd

from utils.helpers import aggregate_metrics


def analyze_by_category(df: pd.DataFrame) -> list[dict[str, Any]]:
    """Aggregate sales, profit, margin, quantity, and loss rate by Category."""
    return aggregate_metrics(df, "category", sort_by="total_sales", ascending=False)


def analyze_by_sub_category(df: pd.DataFrame, sort_by: str = "total_profit") -> list[dict[str, Any]]:
    """Aggregate metrics by Sub-Category (including parent Category for context)."""
    return aggregate_metrics(df, ["category", "sub_category"], sort_by=sort_by, ascending=False)

