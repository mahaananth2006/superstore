"""Milestone 05: Exploratory Data Analysis (EDA) & Visualization Generator."""

import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BACKEND_DIR = PROJECT_ROOT / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from analysis.summary_generator import generate_full_analysis_summary
from preprocessing.data_loader import load_cleaned_dataset


CHARTS_DIR = BACKEND_DIR / "reports" / "eda_charts"
EDA_JSON_PATH = BACKEND_DIR / "reports" / "eda_details.json"


def configure_style() -> None:
    """Apply consistent visual styling across all EDA figures."""
    sns.set_theme(style="whitegrid", context="notebook")
    plt.rcParams["figure.dpi"] = 150
    plt.rcParams["axes.titlesize"] = 12
    plt.rcParams["axes.titleweight"] = "bold"
    plt.rcParams["axes.labelsize"] = 10


def plot_overall_profit_distribution(df: pd.DataFrame) -> None:
    """Chart 1: Transaction profitability breakdown and Sales/Profit distributions."""
    fig, axes = plt.subplots(1, 3, figsize=(16, 4.8))

    status_counts = df["profit_status"].value_counts().reindex(["Profitable", "Loss", "Break-Even"]).fillna(0)
    colors = ["#16a34a", "#dc2626", "#64748b"]
    bars = axes[0].bar(status_counts.index, status_counts.values, color=colors)
    axes[0].set_title("Transactions by Profit Status")
    axes[0].set_ylabel("Number of Transactions")
    for bar in bars:
        val = int(bar.get_height())
        axes[0].text(bar.get_x() + bar.get_width() / 2, val + 120, f"{val:,}\n({val/len(df)*100:.1f}%)", ha="center", va="bottom", fontsize=9)
    axes[0].set_ylim(0, status_counts.max() * 1.18)

    sns.histplot(df["sales"].clip(upper=2000), bins=40, kde=True, color="#2563eb", ax=axes[1])
    axes[1].set_title("Sales Distribution (Clipped at $2,000)")
    axes[1].set_xlabel("Sales ($)")
    axes[1].set_ylabel("Frequency")

    sns.histplot(df["profit"].clip(lower=-500, upper=500), bins=50, kde=True, color="#0f766e", ax=axes[2])
    axes[2].axvline(0, color="#dc2626", linestyle="--", linewidth=1.2)
    axes[2].set_title("Profit Distribution (Clipped [-$500, $500])")
    axes[2].set_xlabel("Profit ($)")
    axes[2].set_ylabel("Frequency")

    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "01_overall_profit_distribution.png", bbox_inches="tight")
    plt.close(fig)


def plot_category_performance(cat_df: pd.DataFrame) -> None:
    """Chart 2: Category-level Sales, Profit, and Profit Margin %."""
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    x = np.arange(len(cat_df))
    width = 0.36
    b1 = axes[0].bar(x - width / 2, cat_df["total_sales"], width, label="Total Sales", color="#2563eb")
    b2 = axes[0].bar(x + width / 2, cat_df["total_profit"], width, label="Total Profit", color="#16a34a")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(cat_df["category"])
    axes[0].set_title("Total Sales vs. Total Profit by Category")
    axes[0].set_ylabel("USD ($)")
    axes[0].legend()
    for bar in list(b1) + list(b2):
        h = bar.get_height()
        axes[0].text(bar.get_x() + bar.get_width() / 2, h + 12000, f"${h:,.0f}", ha="center", va="bottom", fontsize=8)
    axes[0].set_ylim(0, cat_df["total_sales"].max() * 1.15)

    bars_m = axes[1].bar(cat_df["category"], cat_df["profit_margin_pct"], color=["#2563eb", "#0d9488", "#f59e0b"])
    axes[1].set_title("Profit Margin (%) by Category")
    axes[1].set_ylabel("Profit Margin (%)")
    for bar in bars_m:
        h = bar.get_height()
        axes[1].text(bar.get_x() + bar.get_width() / 2, h + 0.4, f"{h:.2f}%", ha="center", va="bottom", fontsize=9)
    axes[1].set_ylim(0, cat_df["profit_margin_pct"].max() * 1.2)

    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "02_category_performance.png", bbox_inches="tight")
    plt.close(fig)


def plot_subcategory_performance(sub_df: pd.DataFrame) -> None:
    """Chart 3: Sub-Category Total Profit and Profit Margin %."""
    sub_sorted = sub_df.sort_values("total_profit", ascending=True)
    fig, axes = plt.subplots(1, 2, figsize=(15, 7))

    profit_colors = ["#dc2626" if p < 0 else "#16a34a" for p in sub_sorted["total_profit"]]
    axes[0].barh(sub_sorted["sub_category"], sub_sorted["total_profit"], color=profit_colors)
    axes[0].axvline(0, color="#1e293b", linewidth=1)
    axes[0].set_title("Total Profit by Sub-Category")
    axes[0].set_xlabel("Total Profit ($)")

    margin_sorted = sub_df.sort_values("profit_margin_pct", ascending=True)
    margin_colors = ["#dc2626" if m < 0 else "#2563eb" for m in margin_sorted["profit_margin_pct"]]
    axes[1].barh(margin_sorted["sub_category"], margin_sorted["profit_margin_pct"], color=margin_colors)
    axes[1].axvline(0, color="#1e293b", linewidth=1)
    axes[1].set_title("Profit Margin (%) by Sub-Category")
    axes[1].set_xlabel("Profit Margin (%)")

    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "03_subcategory_profit_margin.png", bbox_inches="tight")
    plt.close(fig)


def plot_regional_and_state_performance(reg_df: pd.DataFrame, state_highlights: dict) -> None:
    """Chart 4: Regional Sales/Profit and Top 10 vs. Bottom 10 States by Profit."""
    fig, axes = plt.subplots(1, 2, figsize=(15, 5.8))

    x = np.arange(len(reg_df))
    w = 0.36
    axes[0].bar(x - w / 2, reg_df["total_sales"], w, label="Total Sales", color="#3b82f6")
    axes[0].bar(x + w / 2, reg_df["total_profit"], w, label="Total Profit", color="#10b981")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(reg_df["region"])
    axes[0].set_title("Regional Total Sales vs. Total Profit")
    axes[0].set_ylabel("USD ($)")
    axes[0].legend()

    top5 = pd.DataFrame(state_highlights["top_states_by_profit"][:8])
    bot5 = pd.DataFrame(state_highlights["bottom_states_by_profit"][:8])
    combined = pd.concat([bot5, top5], ignore_index=True).sort_values("total_profit", ascending=True)
    colors = ["#dc2626" if v < 0 else "#16a34a" for v in combined["total_profit"]]
    axes[1].barh(combined["state"], combined["total_profit"], color=colors)
    axes[1].axvline(0, color="#1e293b", linewidth=1)
    axes[1].set_title("Top 8 Profitable vs. Bottom 8 States by Profit")
    axes[1].set_xlabel("Total Profit ($)")

    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "04_regional_and_state_performance.png", bbox_inches="tight")
    plt.close(fig)


def plot_discount_impact(tier_df: pd.DataFrame, cat_disc_df: pd.DataFrame) -> None:
    """Chart 5: Total Profit & Loss Rate by Discount Tier and Category x Discount heatmap."""
    fig, axes = plt.subplots(1, 2, figsize=(15, 5.2))

    colors = ["#16a34a" if p >= 0 else "#dc2626" for p in tier_df["total_profit"]]
    bars = axes[0].bar(tier_df["discount_tier"], tier_df["total_profit"], color=colors)
    axes[0].axhline(0, color="#1e293b", linewidth=1)
    axes[0].set_title("Total Profit & Loss Rate by Discount Tier")
    axes[0].set_ylabel("Total Profit ($)")
    axes[0].tick_params(axis="x", rotation=15)
    for bar, loss_rate in zip(bars, tier_df["loss_rate_pct"]):
        h = bar.get_height()
        offset = 10000 if h >= 0 else -8000
        va = "bottom" if h >= 0 else "top"
        axes[0].text(bar.get_x() + bar.get_width() / 2, h + offset, f"${h:,.0f}\n({loss_rate:.1f}% loss)", ha="center", va=va, fontsize=8)
    axes[0].set_ylim(tier_df["total_profit"].min() * 1.45, tier_df["total_profit"].max() * 1.18)

    pivot = cat_disc_df.pivot(index="category", columns="discount_tier", values="profit_margin_pct")
    col_order = [c for c in ["No Discount (0%)", "Low (1%-20%)", "Moderate (21%-40%)", "High (>40%)"] if c in pivot.columns]
    pivot = pivot[col_order]
    sns.heatmap(pivot, annot=True, fmt=".1f", cmap="RdYlGn", center=0, ax=axes[1], cbar_kws={"label": "Profit Margin (%)"})
    axes[1].set_title("Profit Margin (%) Heatmap: Category × Discount Tier")
    axes[1].set_xlabel("Discount Tier")
    axes[1].set_ylabel("Category")

    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "05_discount_impact_analysis.png", bbox_inches="tight")
    plt.close(fig)


def plot_segment_and_shipmode(seg_df: pd.DataFrame, ship_df: pd.DataFrame) -> None:
    """Chart 6: Customer Segment and Ship Mode performance comparison."""
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    x1 = np.arange(len(seg_df))
    w = 0.36
    axes[0].bar(x1 - w / 2, seg_df["total_sales"], w, label="Total Sales", color="#2563eb")
    axes[0].bar(x1 + w / 2, seg_df["total_profit"], w, label="Total Profit", color="#16a34a")
    axes[0].set_xticks(x1)
    axes[0].set_xticklabels([f"{r['segment']}\n({r['profit_margin_pct']}% margin)" for _, r in seg_df.iterrows()])
    axes[0].set_title("Sales & Profit by Customer Segment")
    axes[0].set_ylabel("USD ($)")
    axes[0].legend()

    x2 = np.arange(len(ship_df))
    axes[1].bar(x2 - w / 2, ship_df["total_sales"], w, label="Total Sales", color="#0284c7")
    axes[1].bar(x2 + w / 2, ship_df["total_profit"], w, label="Total Profit", color="#0d9488")
    axes[1].set_xticks(x2)
    axes[1].set_xticklabels([f"{r['ship_mode']}\n({r['profit_margin_pct']}% margin)" for _, r in ship_df.iterrows()])
    axes[1].set_title("Sales & Profit by Ship Mode")
    axes[1].set_ylabel("USD ($)")
    axes[1].legend()

    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "06_segment_and_shipmode.png", bbox_inches="tight")
    plt.close(fig)


def plot_correlation_and_quantity(df: pd.DataFrame, qty_df: pd.DataFrame) -> None:
    """Chart 7: Correlation matrix and Quantity vs. Profit Margin."""
    fig, axes = plt.subplots(1, 2, figsize=(14, 5.2))

    corr_cols = ["sales", "quantity", "discount", "profit", "profit_margin_pct"]
    corr_mat = df[corr_cols].corr(method="pearson")
    sns.heatmap(corr_mat, annot=True, fmt=".3f", cmap="coolwarm", center=0, vmin=-1, vmax=1, ax=axes[0])
    axes[0].set_title("Pearson Correlation Matrix")

    axes[1].plot(qty_df["quantity"], qty_df["profit_margin_pct"], marker="o", color="#2563eb", linewidth=2, label="Profit Margin (%)")
    axes[1].set_title("Profit Margin (%) & Average Profit by Quantity")
    axes[1].set_xlabel("Quantity per Line Item")
    axes[1].set_ylabel("Profit Margin (%)", color="#2563eb")
    ax2 = axes[1].twinx()
    ax2.bar(qty_df["quantity"], qty_df["avg_profit"], alpha=0.25, color="#16a34a", label="Avg Profit ($)")
    ax2.set_ylabel("Average Profit ($)", color="#16a34a")

    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "07_correlation_and_quantity.png", bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    configure_style()

    df = load_cleaned_dataset()
    summary = generate_full_analysis_summary(df, save_report=True)

    # Extra statistical tests / breakdowns for EDA depth
    spearman_corr = df[["sales", "quantity", "discount", "profit", "profit_margin_pct"]].corr(method="spearman").round(4).to_dict()
    discounted = df[df["discount"] > 0]
    non_discounted = df[df["discount"] == 0]
    discount_split = {
        "zero_discount_count": int(len(non_discounted)),
        "zero_discount_total_profit": round(float(non_discounted["profit"].sum()), 2),
        "zero_discount_avg_profit": round(float(non_discounted["profit"].mean()), 2),
        "zero_discount_loss_rate_pct": round(float(non_discounted["is_loss"].mean() * 100.0), 2),
        "discounted_count": int(len(discounted)),
        "discounted_total_profit": round(float(discounted["profit"].sum()), 2),
        "discounted_avg_profit": round(float(discounted["profit"].mean()), 2),
        "discounted_loss_rate_pct": round(float(discounted["is_loss"].mean() * 100.0), 2),
    }

    eda_details = {
        "kpis": summary["kpis"],
        "spearman_correlations": spearman_corr,
        "pearson_correlations": summary["correlations"],
        "discount_split": discount_split,
        "categories": summary["categories"],
        "sub_categories": summary["sub_categories"],
        "regions": summary["regions"],
        "state_highlights": summary["state_highlights"],
        "city_highlights": summary["city_highlights"],
        "discount_tiers": summary["discount_tiers"],
        "discount_rates": summary["discount_rates"],
        "discount_by_category": summary["discount_by_category"],
        "segments": summary["segments"],
        "ship_modes": summary["ship_modes"],
        "quantities": summary["quantities"],
        "loss_hotspots": summary["loss_hotspots"],
    }
    EDA_JSON_PATH.write_text(json.dumps(eda_details, indent=2), encoding="utf-8")

    # Generate all 7 visualizations
    plot_overall_profit_distribution(df)
    plot_category_performance(pd.DataFrame(summary["categories"]))
    plot_subcategory_performance(pd.DataFrame(summary["sub_categories"]))
    plot_regional_and_state_performance(pd.DataFrame(summary["regions"]), summary["state_highlights"])
    plot_discount_impact(pd.DataFrame(summary["discount_tiers"]), pd.DataFrame(summary["discount_by_category"]))
    plot_segment_and_shipmode(pd.DataFrame(summary["segments"]), pd.DataFrame(summary["ship_modes"]))
    plot_correlation_and_quantity(df, pd.DataFrame(summary["quantities"]))

    print(json.dumps(eda_details, indent=2))
    print(f"\nCharts saved to: {CHARTS_DIR}")


if __name__ == "__main__":
    main()

