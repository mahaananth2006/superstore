"""Column name normalization and categorical/numeric format standardization."""

from typing import Any
import pandas as pd

from config import COLUMN_RENAME_MAP


TEXT_COLUMNS = (
    "ship_mode",
    "segment",
    "country",
    "city",
    "state",
    "postal_code",
    "region",
    "category",
    "sub_category",
)


def normalize_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """Rename raw columns to standardized snake_case identifiers."""
    return df.rename(columns=COLUMN_RENAME_MAP).copy()


def standardize_values(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Trim whitespace across text fields and standardize numeric rounding."""
    standardized = normalize_column_names(df)

    for col in TEXT_COLUMNS:
        if col in standardized.columns:
            standardized[col] = standardized[col].astype(str).str.strip()

    for num_col in ("sales", "discount", "profit"):
        if num_col in standardized.columns:
            standardized[num_col] = standardized[num_col].round(4)

    return standardized, {
        "standardized_columns": list(standardized.columns),
        "text_columns_trimmed": [c for c in TEXT_COLUMNS if c in standardized.columns],
    }

