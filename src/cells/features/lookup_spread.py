
from ..importer import *
from ..main import lookup


def lookup_spread(file=None):
    if file is None:
        file = lookup()

    file = Path(file).expanduser()

    if not file.exists():
        raise FileNotFoundError(f"File not found: {file}")

    if not file.is_file():
        raise ValueError(f"Path is not a file: {file}")

    suffix = file.suffix.lower()

    if suffix == ".xlsx":
        df = pd.read_excel(file)
    elif suffix == ".csv":
        df = pd.read_csv(file, sep=None, engine="python")
    else:
        raise ValueError(f"Unsupported extension: {suffix}")

    if df.empty:
        raise ValueError("The spreadsheet has no data.")

    # Filter
    col = input("\nColumn to filter (Enter to skip): ").strip()

    if col:
        if col not in df.columns:
            raise ValueError(
                f"Column '{col}' does not exist. Options: {list(df.columns)}"
            )

        val = input(f"Value to filter by in '{col}': ").strip()

        df = df[
            df[col].astype(str).str.contains(
                val, case=False, na=False, regex=False
            )
        ]

    if df.empty:
        print("\nNo matching rows found.")
        return df

    # Analysis
    print(f"\n> {len(df)} row(s) found:\n")
    print(df.describe(include="all").to_string())

    # Missing values
    missing = df.isnull().sum()

    if missing.any():
        print("\n--- Missing values ---")
        print(missing[missing > 0].to_string())
    else:
        print("\nNo missing values.")

    # Value counts
    cat_cols = df.select_dtypes(include=["object", "category"]).columns

    if len(cat_cols):
        print("\n--- Top values ---")

        for c in cat_cols[:3]:
            print(f"\n{c}:")
            print(df[c].value_counts().head(10).to_string())

    # GroupBy
    grp_col = input("\nGroup by column (Enter to skip): ").strip()
    agg_col = input("Aggregate column (Enter to skip): ").strip()

    if grp_col and agg_col:
        if grp_col not in df.columns or agg_col not in df.columns:
            print("Invalid column name.")
            return df

        if not pd.api.types.is_numeric_dtype(df[agg_col]):
            print(f"Cannot calculate mean: '{agg_col}' is not numeric.")
            return df

        result = df.groupby(grp_col)[agg_col].agg(
            ["count", "mean", "min", "max"]
        )

        print(f"\n--- {agg_col} by {grp_col} ---")
        print(result.to_string())

        save = input("\nExport groupby result to CSV? (y/n): ").strip().lower()

        if save == "y":
            out = Path(input("Output path: ").strip()).expanduser()

            if out.suffix.lower() != ".csv":
                out = out.with_suffix(".csv")

            result.to_csv(out)
            print(f"Saved to {out}")

    return df
