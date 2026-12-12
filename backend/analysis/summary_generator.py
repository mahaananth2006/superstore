"""Combined analytical summary and filter metadata generator."""

import json
from pathlib import Path
from typing import Any
import pandas as pd

from analysis.category_analysis import analyze_by_category, analyze_by_sub_category
from analysis.discount_analysis import (
    analyze_by_discount_rate,
    analyze_by_discount_tier,
    analyze_discount_by_category,
)
from analysis.regional_analysis import (
    analyze_by_region,
    analyze_by_state,
    analyze_top_bottom_cities,
    analyze_top_bottom_states,
)
from analysis.sales_profit_analysis import (
    analyze_profit_status,
    analyze_sales_tiers,
    compute_correlations,
    compute_kpis,
)
from analysis.segment_shipping_analysis import (
    analyze_by_quantity,
    analyze_by_segment,
    analyze_by_ship_mode,
    analyze_loss_hotspots,
)
from config import ANALYSIS_SUMMARY_PATH, DISCOUNT_TIER_ORDER
from utils.helpers import to_native


def get_filter_options(df: pd.DataFrame) -> dict[str, list[str]]:
    """Extract sorted unique values for all interactive dashboard filters."""
    discount_values = set(df["discount_tier"].dropna().astype(str).unique().tolist())
    ordered_discounts = [tier for tier in DISCOUNT_TIER_ORDER if tier in discount_values]

    return {
        "regions": sorted(df["region"].dropna().astype(str).unique().tolist()),
        "states": sorted(df["state"].dropna().astype(str).unique().tolist()),
        "categories": sorted(df["category"].dropna().astype(str).unique().tolist()),
        "sub_categories": sorted(df["sub_category"].dropna().astype(str).unique().tolist()),
        "segments": sorted(df["segment"].dropna().astype(str).unique().tolist()),
        "ship_modes": sorted(df["ship_mode"].dropna().astype(str).unique().tolist()),
        "discount_tiers": ordered_discounts,
        "profit_statuses": ["Profitable", "Break-Even", "Loss"],
    }


def generate_full_analysis_summary(
    df: pd.DataFrame,
    save_report: bool = False,
    report_path: Path = ANALYSIS_SUMMARY_PATH,
) -> dict[str, Any]:
    """Generate the complete analytical payload across all dimensions."""
    summary = to_native({
        "kpis": compute_kpis(df),
        "profit_status": analyze_profit_status(df),
        "sales_tiers": analyze_sales_tiers(df),
        "correlations": compute_correlations(df),
        "categories": analyze_by_category(df),
        "sub_categories": analyze_by_sub_category(df),
        "discount_tiers": analyze_by_discount_tier(df),
        "discount_rates": analyze_by_discount_rate(df),
        "discount_by_category": analyze_discount_by_category(df),
        "regions": analyze_by_region(df),
        "states": analyze_by_state(df),
        "state_highlights": analyze_top_bottom_states(df, limit=10),
        "city_highlights": analyze_top_bottom_cities(df, limit=10),
        "segments": analyze_by_segment(df),
        "ship_modes": analyze_by_ship_mode(df),
        "quantities": analyze_by_quantity(df),
        "loss_hotspots": analyze_loss_hotspots(df, limit=15),
    })

    if save_report:
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    return summary

