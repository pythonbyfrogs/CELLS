
from ..importer import *
from ..main import (
    list_spreadsheet,
)

def list_spread():
    file = Path(list_spreadsheet())

    if not file.exists():
        raise FileNotFoundError(f"File not found: {file}")

    if file.suffix.lower() == ".xlsx":
        df = pd.read_excel(file)
    elif file.suffix.lower() == ".csv":
        df = pd.read_csv(file)
    else:
        raise ValueError(f"Unsupported extension: {file.suffix}")

    # --- Optional filter ---
    col = input("Column to filter (Enter to skip): ").strip()
    if col:
        if col not in df.columns:
            raise ValueError(f"Column '{col}' does not exist. Options: {list(df.columns)}")
        valor = input(f"Value to filter by in '{col}': ")
        df = df[df[col].astype(str).str.contains(valor, na=False)]

    # --- Display ---
    print(f"\n{len(df)} row(s) found:\n")
    print(df.to_string())
