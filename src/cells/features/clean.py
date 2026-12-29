
from ..importer import *
from ..main import clean


def cleaner(file=None):
    if file is None:
        file = clean()

    file = Path(file).expanduser()

    # Validate file
    if not file.exists():
        raise FileNotFoundError(f"File not found: {file}")

    if not file.is_file():
        raise ValueError(f"Path is not a file: {file}")

    suffix = file.suffix.lower()

    if suffix not in [".csv", ".xlsx"]:
        raise ValueError(f"Unsupported extension: {suffix}")

    # Read (Holy error handling dude)
    print(f"Reading: {file.name}")

    try:
        if suffix == ".xlsx":
            df = pd.read_excel(file)
        else:
            df = pd.read_csv(file, sep=None, engine="python")

    except pd.errors.EmptyDataError:
        raise ValueError("The CSV file is empty.")

    except PermissionError:
        raise PermissionError(f"Permission denied: {file}")

    except Exception as error:
        raise RuntimeError(f"Could not read spreadsheet: {error}")

    if df.empty:
        raise ValueError("The spreadsheet has no data.")

    original_rows = len(df)
    original_columns = len(df.columns)

    print(f"Loaded: {original_rows} rows, {original_columns} columns")

    # ---- Cleaner ----


    # Clean column names
    print("\n> Cleaning column names")

    df.columns = (
        df.columns
        .astype(str)
        .str.strip()
        .str.lower()
    )
    print("Removed extra spaces and converted names to lowercase.")


    # Remove duplicates
    print("\n> Removing duplicates")

    duplicates = df.duplicated().sum()
    df = df.drop_duplicates()

    print(f"Removed {duplicates} duplicate rows.")


    # Clean text
    print("\n>Cleaning text")

    text_columns = df.select_dtypes(include="object").columns

    for col in text_columns:
        df[col] = (
            df[col]
            .str.strip()
            .str.replace(r"\s+", " ", regex=True)
        )

        df[col] = df[col].replace("", pd.NA)

        print(f"Cleaned column: {col}")


    # Remove empty rows and columns
    print("\n>Removing empty data")

    empty_rows = df.isna().all(axis=1).sum()
    df = df.dropna(how="all")

    empty_columns = df.isna().all(axis=0).sum()
    df = df.dropna(axis=1, how="all")

    print(f"Removed {empty_rows} completely empty rows.")
    print(f"Removed {empty_columns} completely empty columns.")


    # Export
    print("\n> Exporting spreadsheet")

    output = file.with_name(f"clean_{file.name}")
    counter = 1

    while output.exists():
        output = file.with_name(
            f"clean_{file.stem}_{counter}{suffix}"
        )
        counter += 1

    try:
        if suffix == ".xlsx":
            df.to_excel(output, index=False)
        else:
            df.to_csv(output, index=False)

    except PermissionError:
        raise PermissionError(f"Cannot save file: {output}")

    print("\n== Cleaning complete ==")
    print(f"Original rows: {original_rows}")
    print(f"Final rows: {len(df)}")
    print(f"Original columns: {original_columns}")
    print(f"Final columns: {len(df.columns)}")
    print(f"Saved copy: {output}")

    return df
