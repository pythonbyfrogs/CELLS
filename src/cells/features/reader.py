
from ..importer import *
from ..main import (
    read
)

def reader():
    file = Path(read())

    if not file.exists():
        raise FileNotFoundError(f"File not found: {file}")

    if file.suffix.lower() == ".xlsx":
        df = pd.read_excel(file)
    elif file.suffix.lower() == ".csv":
        df = pd.read_csv(file)
    else:
        raise ValueError(f"Unsupported extension: {file.suffix}")

    print(df.head(20))
