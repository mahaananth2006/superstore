"""Missing value inspection and handling utilities."""

from typing import Any
import pandas as pd


def check_missing_values(df: pd.DataFrame) -> dict[str, Any]:
    """Count null values and blank string cells across all columns."""
    null_counts = {col: int(cnt) for col, cnt in df.isnull().sum().items()}
    blank_counts: dict[str, int] = {}

    for col in df.select_dtypes(exclude=["number"]).columns:
        blank_counts[col] = int((df[col].fillna("").astype(str).str.strip() == "").sum())

    return {
        "null_counts": null_counts,
        "total_nulls": int(sum(null_counts.values())),
        "blank_string_counts": blank_counts,
        "total_blank_strings": int(sum(blank_counts.values())),
    }


def handle_missing_values(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Impute or drop missing values safely if any occur in future runs."""
    result = df.copy()
    actions: dict[str, int] = {"rows_dropped_missing_target": 0, "cells_imputed": 0}

    # Critical financial columns cannot be fabricated safely; drop if null
    critical_cols = [c for c in ("Sales", "Profit", "Quantity", "sales", "profit", "quantity") if c in result.columns]
    if critical_cols:
        before = len(result)
        result = result.dropna(subset=critical_cols)
        actions["rows_dropped_missing_target"] = int(before - len(result))

    for col in result.columns:
        null_cnt = int(result[col].isnull().sum())
        if null_cnt == 0:
            continue
        if pd.api.types.is_numeric_dtype(result[col]):
            result[col] = result[col].fillna(result[col].median())
        else:
            mode_series = result[col].mode(dropna=True)
            fill_val = mode_series.iloc[0] if not mode_series.empty else "Unknown"
            result[col] = result[col].fillna(fill_val)
        actions["cells_imputed"] += null_cnt

    return result, actions

