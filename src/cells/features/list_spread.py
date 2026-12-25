
from ..importer import *
from ..main import (
    list_spreadsheet
)

def editor():
    file = Path(list_spreadsheet())

    if file.suffix.lower() == ".xlsx":
        df = pd.read_excel(file)
    elif file.suffix.lower() == ".csv":
        df = pd.read_csv(file)
    else:
        raise ValueError(f"Unsupported extension: {file.suffix}")