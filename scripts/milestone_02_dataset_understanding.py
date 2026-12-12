"""Milestone 02: Dataset Understanding script for SampleSuperstore.csv."""

from pathlib import Path
import pandas as pd


def analyze_dataset(csv_path: Path) -> None:
    """Load the dataset and print all Milestone 02 profiling metrics."""
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 1000)

    df = pd.read_csv(csv_path)

    print("=== 1. DATASET LOADED ===")
    print(f"File: {csv_path}")

    print("\n=== 2. FIRST FIVE RECORDS ===")
    print(df.head(5).to_string())

    print("\n=== 3. LAST FIVE RECORDS ===")
    print(df.tail(5).to_string())

    print("\n=== 4. SHAPE (ROWS & COLUMNS) ===")
    print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

    print("\n=== 5. COLUMN NAMES ===")
    print(list(df.columns))

    print("\n=== 6. DATA TYPES ===")
    print(df.dtypes.to_string())

    numerical_cols = df.select_dtypes(include=["number"]).columns.tolist()
    categorical_cols = df.select_dtypes(exclude=["number"]).columns.tolist()

    print("\n=== 7. NUMERICAL COLUMNS ===")
    print(numerical_cols)

    print("\n=== 8. CATEGORICAL COLUMNS ===")
    print(categorical_cols)

    print("\n=== 9. DESCRIPTIVE STATISTICS (NUMERICAL) ===")
    print(df[numerical_cols].describe().to_string())

    print("\n=== 9B. DESCRIPTIVE STATISTICS (CATEGORICAL) ===")
    print(df[categorical_cols].describe().to_string())

    print("\n=== 10. UNIQUE VALUES PER COLUMN ===")
    for col in df.columns:
        nunique = df[col].nunique(dropna=False)
        print(f"- {col}: {nunique} unique values")
        if nunique <= 20:
            vc = df[col].value_counts(dropna=False)
            for val, cnt in vc.items():
                print(f"    {val!r}: {cnt}")
        else:
            top_vals = df[col].value_counts(dropna=False).head(5)
            top_str = ", ".join(f"{k!r} ({v})" for k, v in top_vals.items())
            print(f"    Top 5: {top_str}")

    print("\n=== 11. TARGET VARIABLE UNDERSTANDING (Profit) ===")
    profit = df["Profit"]
    profitable = int((profit > 0).sum())
    break_even = int((profit == 0).sum())
    loss_making = int((profit < 0).sum())
    total = len(df)
    print(f"Total records: {total}")
    print(f"Profitable (Profit > 0): {profitable} ({profitable / total * 100:.2f}%)")
    print(f"Break-even (Profit == 0): {break_even} ({break_even / total * 100:.2f}%)")
    print(f"Loss-making (Profit < 0): {loss_making} ({loss_making / total * 100:.2f}%)")
    print(f"Total Sales: {df['Sales'].sum():.4f}")
    print(f"Total Profit: {profit.sum():.4f}")
    print(f"Overall Profit Margin: {profit.sum() / df['Sales'].sum() * 100:.2f}%")
    print(f"Profit Min: {profit.min():.4f}, Median: {profit.median():.4f}, Mean: {profit.mean():.4f}, Max: {profit.max():.4f}, Std: {profit.std():.4f}")
    print(f"Skewness: {profit.skew():.4f}")
    print(f"IQR: {profit.quantile(0.75) - profit.quantile(0.25):.4f} (Q1={profit.quantile(0.25):.4f}, Q3={profit.quantile(0.75):.4f})")


if __name__ == "__main__":
    dataset_path = Path(__file__).resolve().parent.parent / "samplesuperstore" / "SampleSuperstore.csv"
    analyze_dataset(dataset_path)

