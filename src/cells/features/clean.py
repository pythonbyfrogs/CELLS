
from ..importer import *
from ..main import (
    clean,
    edit,
    list as list_spread,
    lookup
)

def cleaner():
    file = Path(clean())

    if not file.exists():
        raise FileNotFoundError(f"File not found: {file}")

    if file.suffix.lower() == ".xlsx":
        df = pd.read_excel(file)
    elif file.suffix.lower() == ".csv":
        df = pd.read_csv(file)
    else:
        raise ValueError(f"Unsupported extension: {file.suffix}")

    df.columns = df.columns.str.strip().str.lower()

    df = df.drop_duplicates()
    df = df.dropna()

    # Text
    for col in df.select_dtypes(include='object').columns:
        df[col] = df[col].str.strip()
        df[col] = df[col].str.replace(r'\s+', ' ', regex=True)
        df[col] = df[col].str.title()
        df[col] = df[col].fillna('N/A')

    # Numeric
    df['age'] = pd.to_numeric(df['age'], errors='coerce')

    # Save
    output = file.with_name(f"clean_{file.name}")
    if file.suffix == ".xlsx":
        df.to_excel(output, index=False)
    else:
        df.to_csv(output, index=False)

    print(f"Saved: {output}")
    return df
