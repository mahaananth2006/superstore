"""Regional, state, and city sales and profitability analysis."""

from typing import Any
import pandas as pd

from utils.helpers import aggregate_metrics


def analyze_by_region(df: pd.DataFrame) -> list[dict[str, Any]]:
    """Aggregate commercial metrics grouped by geographic Region."""
    return aggregate_metrics(df, "region", sort_by="total_sales", ascending=False)


def analyze_by_state(df: pd.DataFrame, sort_by: str = "total_profit", ascending: bool = False) -> list[dict[str, Any]]:
    """Aggregate commercial metrics grouped by State and Region."""
    return aggregate_metrics(df, ["region", "state"], sort_by=sort_by, ascending=ascending)


def analyze_top_bottom_states(df: pd.DataFrame, limit: int = 10) -> dict[str, list[dict[str, Any]]]:
    """Return top profitable states and worst-performing/loss-making states."""
    by_profit_desc = analyze_by_state(df, sort_by="total_profit", ascending=False)
    by_profit_asc = analyze_by_state(df, sort_by="total_profit", ascending=True)
    return {
        "top_states_by_profit": by_profit_desc[:limit],
        "bottom_states_by_profit": by_profit_asc[:limit],
    }


def analyze_top_bottom_cities(df: pd.DataFrame, limit: int = 10) -> dict[str, list[dict[str, Any]]]:
    """Return top profitable cities and worst-performing cities."""
    by_profit_desc = aggregate_metrics(df, ["state", "city"], sort_by="total_profit", ascending=False)
    by_profit_asc = aggregate_metrics(df, ["state", "city"], sort_by="total_profit", ascending=True)
    return {
        "top_cities_by_profit": by_profit_desc[:limit],
        "bottom_cities_by_profit": by_profit_asc[:limit],
    }

