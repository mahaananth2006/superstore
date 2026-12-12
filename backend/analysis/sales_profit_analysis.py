"""Overall commercial KPIs, profit-status distributions, sales tiers, and numeric correlations."""

from typing import Any
import pandas as pd

from config import SALES_TIER_ORDER
from utils.helpers import aggregate_metrics, safe_divide, to_native


def compute_kpis(df: pd.DataFrame) -> dict[str, Any]:
    """Calculate top-level commercial KPI metrics for the filtered dataset."""
    total_transactions = int(len(df))
    if total_transactions == 0:
        return {
            "total_transactions": 0,
            "total_sales": 0.0,
            "total_profit": 0.0,
            "profit_margin_pct": 0.0,
            "total_quantity": 0,
            "avg_discount_pct": 0.0,
            "avg_sales_per_transaction": 0.0,
            "avg_profit_per_transaction": 0.0,
            "profitable_transactions": 0,
            "break_even_transactions": 0,
            "loss_transactions": 0,
            "loss_rate_pct": 0.0,
            "loss_amount_total": 0.0,
            "sales_from_loss_transactions": 0.0,
        }

    total_sales = float(df["sales"].sum())
    total_profit = float(df["profit"].sum())
    profitable_cnt = int((df["profit"] > 0).sum())
    break_even_cnt = int((df["profit"] == 0).sum())
    loss_mask = df["profit"] < 0
    loss_cnt = int(loss_mask.sum())

    return to_native({
        "total_transactions": total_transactions,
        "total_sales": round(total_sales, 2),
        "total_profit": round(total_profit, 2),
        "profit_margin_pct": safe_divide(total_profit, total_sales, scale=100.0, decimals=2),
        "total_quantity": int(df["quantity"].sum()),
        "avg_discount_pct": round(float(df["discount"].mean() * 100.0), 2),
        "avg_sales_per_transaction": round(float(df["sales"].mean()), 2),
        "avg_profit_per_transaction": round(float(df["profit"].mean()), 2),
        "profitable_transactions": profitable_cnt,
        "break_even_transactions": break_even_cnt,
        "loss_transactions": loss_cnt,
        "loss_rate_pct": safe_divide(loss_cnt, total_transactions, scale=100.0, decimals=2),
        "loss_amount_total": round(float(df.loc[loss_mask, "profit"].sum()), 2),
        "sales_from_loss_transactions": round(float(df.loc[loss_mask, "sales"].sum()), 2),
    })


def analyze_profit_status(df: pd.DataFrame) -> list[dict[str, Any]]:
    """Summarize transaction metrics grouped by profitability status."""
    return aggregate_metrics(df, "profit_status", sort_by="transactions", ascending=False)


def analyze_sales_tiers(df: pd.DataFrame) -> list[dict[str, Any]]:
    """Summarize transaction metrics ordered by predefined sales tiers."""
    rows = aggregate_metrics(df, "sales_tier", sort_by=None)
    order_map = {label: idx for idx, label in enumerate(SALES_TIER_ORDER)}
    return sorted(rows, key=lambda r: order_map.get(r["sales_tier"], 99))


def compute_correlations(df: pd.DataFrame) -> dict[str, dict[str, float]]:
    """Compute Pearson correlation matrix among core numeric commercial variables."""
    numeric_cols = ["sales", "quantity", "discount", "profit", "profit_margin_pct"]
    if len(df) < 2:
        return {col: {c: 0.0 for c in numeric_cols} for col in numeric_cols}

    corr = df[numeric_cols].corr(method="pearson").fillna(0.0).round(4)
    return to_native(corr.to_dict())

