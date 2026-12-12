"""Post-preprocessing validation and raw-vs-cleaned reconciliation."""

from typing import Any
import numpy as np
import pandas as pd

from preprocessing.duplicate_check import check_duplicates
from preprocessing.missing_values import check_missing_values
from utils.helpers import DataValidationError


def validate_cleaned_dataset(df: pd.DataFrame) -> dict[str, Any]:
    """Verify zero nulls, zero duplicates, valid 5-digit postal codes, and finite derived columns."""
    missing = check_missing_values(df)
    dups = check_duplicates(df)
    postal_lengths = {
        int(k): int(v)
        for k, v in df["postal_code"].astype(str).str.len().value_counts().to_dict().items()
    }

    if missing["total_nulls"] > 0:
        raise DataValidationError(f"Cleaned dataset still contains nulls: {missing['null_counts']}")
    if dups["exact_duplicate_count"] > 0:
        raise DataValidationError(f"Cleaned dataset still contains {dups['exact_duplicate_count']} duplicates.")
    if list(postal_lengths.keys()) != [5]:
        raise DataValidationError(f"Unexpected postal_code lengths found: {postal_lengths}")

    loss_flag_consistent = bool(((df["profit"] < 0).astype(int) == df["is_loss"]).all())
    margin_finite = bool(np.isfinite(df["profit_margin_pct"]).all())
    if not loss_flag_consistent or not margin_finite:
        raise DataValidationError("Derived column integrity check failed.")

    return {
        "total_nulls_after": missing["total_nulls"],
        "duplicates_after": dups["exact_duplicate_count"],
        "postal_code_lengths_after": postal_lengths,
        "loss_flag_consistent": loss_flag_consistent,
        "margin_finite": margin_finite,
    }


def compare_raw_and_cleaned(raw_df: pd.DataFrame, cleaned_df: pd.DataFrame) -> dict[str, Any]:
    """Reconcile row counts, column counts, and financial totals between raw and cleaned data."""
    raw_sales = float(raw_df["Sales"].sum())
    cleaned_sales = float(cleaned_df["sales"].sum())
    raw_profit = float(raw_df["Profit"].sum())
    cleaned_profit = float(cleaned_df["profit"].sum())
    raw_qty = int(raw_df["Quantity"].sum())
    cleaned_qty = int(cleaned_df["quantity"].sum())

    return {
        "raw_rows": int(raw_df.shape[0]),
        "raw_columns": int(raw_df.shape[1]),
        "cleaned_rows": int(cleaned_df.shape[0]),
        "cleaned_columns": int(cleaned_df.shape[1]),
        "raw_total_sales": round(raw_sales, 4),
        "cleaned_total_sales": round(cleaned_sales, 4),
        "sales_diff_from_raw": round(raw_sales - cleaned_sales, 4),
        "raw_total_profit": round(raw_profit, 4),
        "cleaned_total_profit": round(cleaned_profit, 4),
        "profit_diff_from_raw": round(raw_profit - cleaned_profit, 4),
        "raw_total_quantity": raw_qty,
        "cleaned_total_quantity": cleaned_qty,
        "quantity_diff_from_raw": raw_qty - cleaned_qty,
        "cleaned_profit_margin_pct": round(cleaned_profit / cleaned_sales * 100.0, 2) if cleaned_sales else 0.0,
    }

