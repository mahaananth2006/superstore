"""Duplicate detection and removal utilities."""

from typing import Any
import pandas as pd


def check_duplicates(df: pd.DataFrame) -> dict[str, Any]:
    """Identify exact duplicate rows in the dataset."""
    dup_mask = df.duplicated(keep="first")
    return {
        "exact_duplicate_count": int(dup_mask.sum()),
        "total_rows_checked": int(len(df)),
    }


def remove_duplicates(df: pd.DataFrame, keep: str = "first") -> tuple[pd.DataFrame, dict[str, int]]:
    """Drop exact duplicate rows while preserving the first occurrence."""
    before_rows = len(df)
    deduped = df.drop_duplicates(keep=keep).reset_index(drop=True)
    after_rows = len(deduped)
    return deduped, {
        "rows_before": int(before_rows),
        "duplicates_removed": int(before_rows - after_rows),
        "rows_after": int(after_rows),
    }

