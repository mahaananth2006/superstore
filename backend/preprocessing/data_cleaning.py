"""Data quality checks and cleaning utilities for numeric ranges and postal code types."""

from typing import Any
import pandas as pd

from preprocessing.duplicate_check import remove_duplicates
from preprocessing.missing_values import handle_missing_values
from utils.helpers import DataValidationError


def check_invalid_records(df: pd.DataFrame) -> dict[str, Any]:
    """Check invalid numeric ranges and truncated 4-digit US postal codes."""
    postal_lengths = {
        int(k): int(v)
        for k, v in df["Postal Code"].astype(str).str.strip().str.len().value_counts().to_dict().items()
    }
    return {
        "sales_non_positive": int((df["Sales"] <= 0).sum()),
        "quantity_non_positive": int((df["Quantity"] <= 0).sum()),
        "discount_out_of_range": int(((df["Discount"] < 0) | (df["Discount"] > 1)).sum()),
        "postal_code_raw_lengths": postal_lengths,
        "postal_code_short_length_count": int(postal_lengths.get(4, 0)),
    }


def clean_dataset(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Apply missing-value handling, duplicate removal, invalid-row filtering, and type fixes."""
    cleaned, missing_actions = handle_missing_values(df)
    cleaned, dup_stats = remove_duplicates(cleaned)

    # Filter out invalid numeric values if present in future datasets
    before_valid = len(cleaned)
    cleaned = cleaned[
        (cleaned["Sales"] > 0)
        & (cleaned["Quantity"] > 0)
        & (cleaned["Discount"] >= 0)
        & (cleaned["Discount"] <= 1)
    ].reset_index(drop=True)
    invalid_removed = int(before_valid - len(cleaned))

    if cleaned.empty:
        raise DataValidationError("All rows were removed during data cleaning.")

    # Restore leading zeros on 4-digit US postal codes
    try:
        cleaned["Postal Code"] = (
            cleaned["Postal Code"]
            .astype(int)
            .astype(str)
            .str.strip()
            .str.zfill(5)
        )
    except (ValueError, TypeError) as exc:
        raise DataValidationError("Failed to normalize Postal Code values to 5-digit strings.") from exc

    # Enforce explicit numeric dtypes
    cleaned["Sales"] = pd.to_numeric(cleaned["Sales"], errors="raise").astype(float)
    cleaned["Quantity"] = pd.to_numeric(cleaned["Quantity"], errors="raise").astype(int)
    cleaned["Discount"] = pd.to_numeric(cleaned["Discount"], errors="raise").astype(float)
    cleaned["Profit"] = pd.to_numeric(cleaned["Profit"], errors="raise").astype(float)

    return cleaned, {
        "missing_actions": missing_actions,
        "duplicate_stats": dup_stats,
        "invalid_rows_removed": invalid_removed,
        "rows_after_cleaning": int(len(cleaned)),
    }

