"""Reusable helper functions for filtering, aggregation, error responses, and JSON safety."""

from typing import Any, Mapping
import numpy as np
import pandas as pd


class DataValidationError(ValueError):
    """Raised when dataset schema, values, or query parameters are invalid."""


def safe_divide(numerator: float, denominator: float, scale: float = 1.0, decimals: int = 2) -> float:
    """Safely divide two numbers, returning 0.0 when denominator is zero."""
    if denominator == 0 or pd.isna(denominator) or pd.isna(numerator):
        return 0.0
    return round(float(numerator) / float(denominator) * scale, decimals)


def to_native(value: Any) -> Any:
    """Recursively convert NumPy/Pandas scalar types to native Python types for JSON serialization."""
    if isinstance(value, dict):
        return {str(k): to_native(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [to_native(v) for v in value]
    if isinstance(value, (np.integer,)):
        return int(value)
    if isinstance(value, (np.floating,)):
        val = float(value)
        return 0.0 if np.isnan(val) or np.isinf(val) else val
    if isinstance(value, (np.bool_,)):
        return bool(value)
    return value


def apply_filters(df: pd.DataFrame, filters: Mapping[str, Any], allowed_columns: tuple[str, ...]) -> pd.DataFrame:
    """Filter a DataFrame using single values or comma-separated lists per allowed column."""
    filtered = df
    for col, raw_val in filters.items():
        if col not in allowed_columns or raw_val is None:
            continue
        if isinstance(raw_val, str):
            values = [v.strip() for v in raw_val.split(",") if v.strip() and v.strip().lower() != "all"]
        elif isinstance(raw_val, (list, tuple, set)):
            values = [str(v).strip() for v in raw_val if str(v).strip() and str(v).strip().lower() != "all"]
        else:
            values = [str(raw_val).strip()]

        if not values:
            continue

        if col not in filtered.columns:
            raise DataValidationError(f"Filter column '{col}' does not exist in dataset.")
        filtered = filtered[filtered[col].astype(str).isin(values)]

    return filtered


def aggregate_metrics(
    df: pd.DataFrame,
    group_cols: str | list[str],
    sort_by: str | None = "total_sales",
    ascending: bool = False,
) -> list[dict[str, Any]]:
    """Aggregate standard commercial KPIs grouped by one or more columns."""
    cols = [group_cols] if isinstance(group_cols, str) else list(group_cols)
    if df.empty:
        return []

    grouped = (
        df.groupby(cols, dropna=False, observed=False)
        .agg(
            transactions=("sales", "count"),
            total_sales=("sales", "sum"),
            total_profit=("profit", "sum"),
            total_quantity=("quantity", "sum"),
            avg_discount=("discount", "mean"),
            avg_sales=("sales", "mean"),
            avg_profit=("profit", "mean"),
            loss_transactions=("is_loss", "sum"),
        )
        .reset_index()
    )

    grouped["profit_margin_pct"] = np.where(
        grouped["total_sales"] != 0,
        (grouped["total_profit"] / grouped["total_sales"]) * 100.0,
        0.0,
    ).round(2)
    grouped["avg_discount_pct"] = (grouped["avg_discount"] * 100.0).round(2)
    grouped["loss_rate_pct"] = ((grouped["loss_transactions"] / grouped["transactions"]) * 100.0).round(2)

    for num_col in ("total_sales", "total_profit", "avg_sales", "avg_profit"):
        grouped[num_col] = grouped[num_col].round(2)

    grouped = grouped.drop(columns=["avg_discount"])

    if sort_by and sort_by in grouped.columns:
        grouped = grouped.sort_values(by=sort_by, ascending=ascending, kind="mergesort")

    return to_native(grouped.to_dict(orient="records"))


def error_response(message: str, status_code: int = 400, details: Any = None) -> tuple[dict[str, Any], int]:
    """Create a consistent JSON error payload with HTTP status code."""
    payload: dict[str, Any] = {"status": "error", "message": message}
    if details is not None:
        payload["details"] = to_native(details)
    return payload, status_code

