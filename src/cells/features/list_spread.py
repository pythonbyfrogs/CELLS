
from ..importer import *
from ..main import list_spreadsheet


def list_spread(file=None):
    if file is None:
        file = list_spreadsheet()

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

    # Optional filter
    col = input("\nColumn to filter (Enter to skip): ").strip()

    if col:
        if col not in df.columns:
            raise ValueError(
                f"Column '{col}' does not exist. "
                f"Options: {list(df.columns)}"
            )

        value = input(f"Value to filter by in '{col}': ").strip()

        df = df[
            df[col].astype(str).str.contains(
                value,
                case=False,
                na=False,
                regex=False
            )
        ]

    # Display
    print(f"\n> {len(df)} row(s) found:\n")
    print(df.to_string(index=False))

    return df
