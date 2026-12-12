"""Dataset loading utilities for raw and cleaned Superstore files."""

from pathlib import Path
import pandas as pd

from config import CLEANED_DATA_PATH, RAW_DATA_PATH
from utils.helpers import DataValidationError


EXPECTED_RAW_COLUMNS = (
    "Ship Mode",
    "Segment",
    "Country",
    "City",
    "State",
    "Postal Code",
    "Region",
    "Category",
    "Sub-Category",
    "Sales",
    "Quantity",
    "Discount",
    "Profit",
)


def load_csv_dataset(file_path: Path, dtype: dict | None = None) -> pd.DataFrame:
    """Load a CSV file into a Pandas DataFrame with existence and emptiness checks."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Dataset file not found: {path}")
    if path.stat().st_size == 0:
        raise DataValidationError(f"Dataset file is empty: {path}")

    df = pd.read_csv(path, dtype=dtype)
    if df.empty:
        raise DataValidationError(f"Loaded DataFrame contains zero rows: {path}")
    return df


def load_raw_dataset(file_path: Path = RAW_DATA_PATH) -> pd.DataFrame:
    """Load the raw Superstore CSV and validate required source columns."""
    df = load_csv_dataset(file_path)
    missing_cols = [col for col in EXPECTED_RAW_COLUMNS if col not in df.columns]
    if missing_cols:
        raise DataValidationError(f"Raw dataset missing required columns: {missing_cols}")
    return df


def load_cleaned_dataset(file_path: Path = CLEANED_DATA_PATH) -> pd.DataFrame:
    """Load the cleaned Superstore CSV preserving 5-digit string postal codes."""
    return load_csv_dataset(file_path, dtype={"postal_code": str})

