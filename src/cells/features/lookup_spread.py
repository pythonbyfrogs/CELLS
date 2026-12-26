
from ..importer import *
from ..main import (
    lookup,
)

def lookup_spread():
    file = Path(lookup())

    if not file.exists():
        raise FileNotFoundError(f"File not found: {file}")

    if file.suffix.lower() == ".xlsx":
        df = pd.read_excel(file)
    elif file.suffix.lower() == ".csv":
        df = pd.read_csv(file)
    else:
        raise ValueError(f"Unsupported extension: {file.suffix}")

    # --- Filter ---
    col = input("Column to filter (Enter to skip): ").strip()
    if col:
        if col not in df.columns:
            raise ValueError(f"Column '{col}' does not exist. Options: {list(df.columns)}")
        val = input(f"Value to filter by in '{col}': ")
        df = df[df[col].astype(str).str.contains(val, na=False)]

    # --- Analysis ---
    print(f"\n{len(df)} row(s) found:\n")
    print(df.describe(include="all"))

    # Missing values
    missing = df.isnull().sum()
    if missing.any():
        print("\n--- Missing values ---")
        print(missing[missing > 0])

    # Value counts (top 10)
    cat_cols = df.select_dtypes(include=["object"]).columns
    if len(cat_cols):
        print("\n--- Top values ---")
        for c in cat_cols[:3]:
            print(f"\n{c}:")
            print(df[c].value_counts().head(10))

    # GroupBy
    grp_col = input("\nGroup by column (Enter to skip): ").strip()
    agg_col = input("Aggregate column (Enter to skip): ").strip()
    if grp_col and agg_col:
        result = df.groupby(grp_col)[agg_col].agg(["count", "mean", "min", "max"])
        print(f"\n--- {agg_col} by {grp_col} ---")
        print(result)

        save = input("Export groupby result to CSV? (y/n): ").strip().lower()
        if save == "y":
            out = input("Output path: ").strip()
            result.to_csv(out, index=False)
            print(f"Saved to {out}")
