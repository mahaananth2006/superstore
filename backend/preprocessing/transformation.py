"""Feature engineering, tier bucketing, and IQR outlier flagging."""

from typing import Any
import numpy as np
import pandas as pd


def flag_iqr_outliers(df: pd.DataFrame, columns: tuple[str, ...] = ("sales", "profit")) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Flag IQR outliers without deleting genuine commercial transactions."""
    result = df.copy()
    outlier_summary: dict[str, Any] = {}

    for col in columns:
        q1 = float(result[col].quantile(0.25))
        q3 = float(result[col].quantile(0.75))
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        flag_col = f"is_{col}_outlier_iqr"
        result[flag_col] = ((result[col] < lower) | (result[col] > upper)).astype(int)

        outlier_summary[col] = {
            "q1": round(q1, 4),
            "q3": round(q3, 4),
            "iqr": round(iqr, 4),
            "lower_bound": round(lower, 4),
            "upper_bound": round(upper, 4),
            "outlier_count": int(result[flag_col].sum()),
            "outlier_pct": round(float(result[flag_col].mean() * 100.0), 2),
        }

    return result, outlier_summary


def create_analytical_features(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Derive margin, unit price, loss flag, status, and discount/sales tiers."""
    transformed = df.copy()

    transformed["profit_margin_pct"] = np.where(
        transformed["sales"] != 0,
        (transformed["profit"] / transformed["sales"]) * 100.0,
        0.0,
    ).round(2)

    transformed["unit_sales_price"] = np.where(
        transformed["quantity"] != 0,
        transformed["sales"] / transformed["quantity"],
        0.0,
    ).round(4)

    transformed["is_loss"] = (transformed["profit"] < 0).astype(int)
    transformed["profit_status"] = np.where(
        transformed["profit"] > 0,
        "Profitable",
        np.where(transformed["profit"] < 0, "Loss", "Break-Even"),
    )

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

    transformed, outlier_summary = flag_iqr_outliers(transformed)
    return transformed, {"outliers": outlier_summary, "derived_columns": [
        "profit_margin_pct",
        "unit_sales_price",
        "is_loss",
        "profit_status",
        "discount_tier",
        "sales_tier",
        "is_sales_outlier_iqr",
        "is_profit_outlier_iqr",
    ]}

