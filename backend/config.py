"""Centralized configuration for the Superstore Sales & Profit Analytics backend."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent

RAW_DATA_PATH = PROJECT_ROOT / "samplesuperstore" / "SampleSuperstore.csv"
DATA_DIR = BASE_DIR / "data"
CLEANED_DATA_PATH = DATA_DIR / "cleaned_superstore.csv"
REPORTS_DIR = BASE_DIR / "reports"

PREPROCESSING_REPORT_PATH = REPORTS_DIR / "preprocessing_report.json"
ANALYSIS_SUMMARY_PATH = REPORTS_DIR / "analysis_summary.json"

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

FILTERABLE_COLUMNS = (
    "region",
    "state",
    "category",
    "sub_category",
    "segment",
    "ship_mode",
    "discount_tier",
    "profit_status",
)

DISCOUNT_TIER_ORDER = [
    "No Discount (0%)",
    "Low (1%-20%)",
    "Moderate (21%-40%)",
    "High (>40%)",
]

SALES_TIER_ORDER = [
    "Low (<$50)",
    "Medium ($50-$200)",
    "High ($200-$500)",
    "Enterprise (>$500)",
]

FLASK_HOST = "127.0.0.1"
FLASK_PORT = 5000
FLASK_DEBUG = False

