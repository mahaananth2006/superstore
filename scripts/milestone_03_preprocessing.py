"""Milestone 03: Data Preprocessing Pipeline for SampleSuperstore.csv."""

from pathlib import Path
import json
import pandas as pd
import numpy as np


COLUMN_RENAME_MAP = {
    "Ship Mode": "ship_mode",
    "Segment": "segment",
    "Country": "country",
    "City": "city",
    "State": "state",
    "Postal Code": "postal_code",
    "Region": "region",
    "Category": "category",
    "Sub-Category": "sub_category",
    "Sales": "sales",
    "Quantity": "quantity",
    "Discount": "discount",
    "Profit": "profit",
}


def run_quality_check(df: pd.DataFrame) -> dict:
    """Step 1: Audit missing values, duplicates, types, inconsistencies, and invalid values."""
    missing = {col: int(cnt) for col, cnt in df.isnull().sum().items()}
    duplicate_count = int(df.duplicated().sum())

    cat_cols = df.select_dtypes(exclude=["number"]).columns.tolist()
    whitespace_issues = {}
    empty_string_issues = {}
    case_inconsistencies = {}

    for col in cat_cols:
        s = df[col].astype(str)
        whitespace_issues[col] = int((s != s.str.strip()).sum())
        empty_string_issues[col] = int((s.str.strip() == "").sum())
        case_inconsistencies[col] = int(df[col].nunique() - s.str.strip().str.lower().nunique())

    postal_lengths = {int(k): int(v) for k, v in df["Postal Code"].astype(str).str.len().value_counts().to_dict().items()}
    invalid_records = {
        "sales_non_positive": int((df["Sales"] <= 0).sum()),
        "quantity_non_positive": int((df["Quantity"] <= 0).sum()),
        "discount_out_of_range": int(((df["Discount"] < 0) | (df["Discount"] > 1)).sum()),
        "postal_code_short_length_count": postal_lengths.get(4, 0),
    }

    return {
        "raw_rows": int(df.shape[0]),
        "raw_columns": int(df.shape[1]),
        "dtypes": {col: str(dtype) for col, dtype in df.dtypes.items()},
        "missing_values": missing,
        "exact_duplicate_rows": duplicate_count,
        "whitespace_issues": whitespace_issues,
        "empty_string_issues": empty_string_issues,
        "case_inconsistencies": case_inconsistencies,
        "postal_code_raw_lengths": postal_lengths,
        "invalid_records": invalid_records,
        "raw_total_sales": round(float(df["Sales"].sum()), 4),
        "raw_total_profit": round(float(df["Profit"].sum()), 4),
        "raw_total_quantity": int(df["Quantity"].sum()),
    }


def clean_data(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Step 2: Remove exact duplicates, fix Postal Code type/padding, and enforce numeric types."""
    cleaned = df.copy()
    before_rows = len(cleaned)

    # Remove exact duplicate rows
    cleaned = cleaned.drop_duplicates(keep="first").reset_index(drop=True)
    removed_duplicates = before_rows - len(cleaned)

    # Correct Postal Code to 5-character zero-padded string
    cleaned["Postal Code"] = (
        cleaned["Postal Code"]
        .astype(int)
        .astype(str)
        .str.strip()
        .str.zfill(5)
    )

    # Enforce explicit numeric dtypes
    cleaned["Sales"] = pd.to_numeric(cleaned["Sales"], errors="raise").astype(float)
    cleaned["Quantity"] = pd.to_numeric(cleaned["Quantity"], errors="raise").astype(int)
    cleaned["Discount"] = pd.to_numeric(cleaned["Discount"], errors="raise").astype(float)
    cleaned["Profit"] = pd.to_numeric(cleaned["Profit"], errors="raise").astype(float)

    cleaning_stats = {
        "rows_before_cleaning": int(before_rows),
        "duplicates_removed": int(removed_duplicates),
        "rows_after_cleaning": int(len(cleaned)),
    }
    return cleaned, cleaning_stats


def standardize_data(df: pd.DataFrame) -> pd.DataFrame:
    """Step 3: Normalize column names to snake_case and trim categorical text fields."""
    standardized = df.rename(columns=COLUMN_RENAME_MAP).copy()

    text_cols = ["ship_mode", "segment", "country", "city", "state", "postal_code", "region", "category", "sub_category"]
    for col in text_cols:
        standardized[col] = standardized[col].astype(str).str.strip()

    # Round currency/rate metrics consistently for clean storage while keeping precision
    standardized["sales"] = standardized["sales"].round(4)
    standardized["discount"] = standardized["discount"].round(4)
    standardized["profit"] = standardized["profit"].round(4)

    return standardized


def transform_data(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Step 4: Create analytical derived columns, encodings, and IQR outlier flags (preserving genuine records)."""
    transformed = df.copy()

    # Analytical financial metrics
    transformed["profit_margin_pct"] = np.where(
        transformed["sales"] != 0,
        (transformed["profit"] / transformed["sales"]) * 100.0,
        0.0,
    ).round(2)
    transformed["unit_sales_price"] = (transformed["sales"] / transformed["quantity"]).round(4)

    # Encodings & status labels
    transformed["is_loss"] = (transformed["profit"] < 0).astype(int)
    transformed["profit_status"] = np.where(
        transformed["profit"] > 0,
        "Profitable",
        np.where(transformed["profit"] < 0, "Loss", "Break-Even"),
    )

    # Analytical tier buckets
    transformed["discount_tier"] = pd.cut(
        transformed["discount"],
        bins=[-0.001, 0.0, 0.2, 0.4, 1.0],
        labels=["No Discount (0%)", "Low (1%-20%)", "Moderate (21%-40%)", "High (>40%)"],
    ).astype(str)

    transformed["sales_tier"] = pd.cut(
        transformed["sales"],
        bins=[-0.001, 50.0, 200.0, 500.0, float("inf")],
        labels=["Low (<$50)", "Medium ($50-$200)", "High ($200-$500)", "Enterprise (>$500)"],
    ).astype(str)

    # IQR outlier flags (flag without dropping genuine high-value/loss transactions)
    outlier_summary = {}
    for col in ["sales", "profit"]:
        q1 = float(transformed[col].quantile(0.25))
        q3 = float(transformed[col].quantile(0.75))
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        flag_col = f"is_{col}_outlier_iqr"
        transformed[flag_col] = ((transformed[col] < lower) | (transformed[col] > upper)).astype(int)
        outlier_summary[col] = {
            "q1": round(q1, 4),
            "q3": round(q3, 4),
            "iqr": round(iqr, 4),
            "lower_bound": round(lower, 4),
            "upper_bound": round(upper, 4),
            "outlier_count": int(transformed[flag_col].sum()),
            "outlier_pct": round(float(transformed[flag_col].mean() * 100.0), 2),
        }

    return transformed, outlier_summary


def validate_data(raw_df: pd.DataFrame, cleaned_df: pd.DataFrame) -> dict:
    """Step 5: Re-verify nulls, duplicates, derived columns, and compare raw vs cleaned totals."""
    nulls_after = {col: int(cnt) for col, cnt in cleaned_df.isnull().sum().items()}
    duplicates_after = int(cleaned_df.duplicated().sum())
    postal_lengths_after = {int(k): int(v) for k, v in cleaned_df["postal_code"].astype(str).str.len().value_counts().to_dict().items()}

    loss_flag_consistent = bool(((cleaned_df["profit"] < 0).astype(int) == cleaned_df["is_loss"]).all())
    margin_finite = bool(np.isfinite(cleaned_df["profit_margin_pct"]).all())

    return {
        "cleaned_rows": int(cleaned_df.shape[0]),
        "cleaned_columns": int(cleaned_df.shape[1]),
        "total_nulls_after": int(sum(nulls_after.values())),
        "duplicates_after": duplicates_after,
        "postal_code_lengths_after": postal_lengths_after,
        "loss_flag_consistent": loss_flag_consistent,
        "margin_finite": margin_finite,
        "cleaned_total_sales": round(float(cleaned_df["sales"].sum()), 4),
        "cleaned_total_profit": round(float(cleaned_df["profit"].sum()), 4),
        "cleaned_total_quantity": int(cleaned_df["quantity"].sum()),
        "cleaned_profit_margin_pct": round(float(cleaned_df["profit"].sum() / cleaned_df["sales"].sum() * 100.0), 2),
        "sales_diff_from_raw": round(float(raw_df["Sales"].sum() - cleaned_df["sales"].sum()), 4),
        "profit_diff_from_raw": round(float(raw_df["Profit"].sum() - cleaned_df["profit"].sum()), 4),
        "quantity_diff_from_raw": int(raw_df["Quantity"].sum() - cleaned_df["quantity"].sum()),
    }


def main() -> None:
    project_root = Path(__file__).resolve().parent.parent
    raw_path = project_root / "samplesuperstore" / "SampleSuperstore.csv"
    cleaned_path = project_root / "backend" / "data" / "cleaned_superstore.csv"
    cleaned_path.parent.mkdir(parents=True, exist_ok=True)

    raw_df = pd.read_csv(raw_path)
    quality_report = run_quality_check(raw_df)
    cleaned_df, cleaning_stats = clean_data(raw_df)
    standardized_df = standardize_data(cleaned_df)
    transformed_df, outlier_summary = transform_data(standardized_df)
    validation_report = validate_data(raw_df, transformed_df)

    transformed_df.to_csv(cleaned_path, index=False)

    summary = {
        "quality_check": quality_report,
        "cleaning": cleaning_stats,
        "outliers": outlier_summary,
        "validation": validation_report,
        "cleaned_columns": list(transformed_df.columns),
    }
    print(json.dumps(summary, indent=2))
    print(f"\nSaved cleaned dataset to: {cleaned_path}")


if __name__ == "__main__":
    main()

