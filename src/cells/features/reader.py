
from ..importer import *
from ..main import read


def reader(file=None):
    if file is None:
        file = read()

    file = Path(file).expanduser()

    if not file.exists():
        raise FileNotFoundError(f"File not found: {file}")

    if not file.is_file():
        raise ValueError(f"Path is not a file: {file}")

    suffix = file.suffix.lower()

    if suffix not in [".csv", ".xlsx"]:
        raise ValueError(f"Unsupported extension: {suffix}")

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

    print(f"\n{df.to_string(index=False)}")

    return df
