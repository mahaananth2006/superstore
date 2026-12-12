"""End-to-end preprocessing pipeline orchestrator."""

import json
from pathlib import Path
from typing import Any

from config import CLEANED_DATA_PATH, PREPROCESSING_REPORT_PATH, RAW_DATA_PATH
from preprocessing.data_cleaning import check_invalid_records, clean_dataset
from preprocessing.data_loader import load_raw_dataset
from preprocessing.duplicate_check import check_duplicates
from preprocessing.missing_values import check_missing_values
from preprocessing.standardization import standardize_values
from preprocessing.transformation import create_analytical_features
from preprocessing.validation import compare_raw_and_cleaned, validate_cleaned_dataset
from utils.helpers import to_native


def run_preprocessing_pipeline(
    raw_path: Path = RAW_DATA_PATH,
    cleaned_path: Path = CLEANED_DATA_PATH,
    report_path: Path = PREPROCESSING_REPORT_PATH,
) -> dict[str, Any]:
    """Execute all preprocessing steps, persist cleaned CSV, and write JSON summary."""
    raw_df = load_raw_dataset(raw_path)

    quality_check = {
        "missing_values": check_missing_values(raw_df),
        "duplicates": check_duplicates(raw_df),
        "invalid_records": check_invalid_records(raw_df),
        "raw_dtypes": {col: str(dtype) for col, dtype in raw_df.dtypes.items()},
    }

    cleaned_df, cleaning_report = clean_dataset(raw_df)
    standardized_df, standardization_report = standardize_values(cleaned_df)
    transformed_df, transformation_report = create_analytical_features(standardized_df)

    validation_checks = validate_cleaned_dataset(transformed_df)
    reconciliation = compare_raw_and_cleaned(raw_df, transformed_df)

    cleaned_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.parent.mkdir(parents=True, exist_ok=True)

    transformed_df.to_csv(cleaned_path, index=False)

    summary = to_native({
        "status": "success",
        "raw_path": str(raw_path),
        "cleaned_path": str(cleaned_path),
        "quality_check": quality_check,
        "cleaning": cleaning_report,
        "standardization": standardization_report,
        "transformation": transformation_report,
        "validation": validation_checks,
        "reconciliation": reconciliation,
    })

    report_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary

