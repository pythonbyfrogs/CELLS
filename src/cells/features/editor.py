
from ..importer import *
from ..main import (
    edit
)

def editor():
    file = Path(edit())

    if not file.exists():
        raise FileNotFoundError(f"File not found: {file}")

    if file.suffix.lower() == ".xlsx":
        df = pd.read_excel(file)
    elif file.suffix.lower() == ".csv":
        df = pd.read_csv(file)
    else:
        raise ValueError(f"Unsupported extension: {file.suffix}")

    while True:
        print("\n[1] Remove row")
        print("[2] Remove column")
        print("[3] Rename column")
        print("[4] Replace value in a row")
        print("[5] Preview")
        print("[6] Save & Exit")
        print("[0] Exit without saving")

        choice = input("\nEnter an option: ")

        if choice == "1":
            idx = int(input("Row index (0-based): "))
            df = df.drop(index=idx).reset_index(drop=True)
            print(f"Row {idx} removed.")

        elif choice == "2":
            col = input("Column name: ")
            df = df.drop(columns=[col])
            print(f"Column '{col}' removed.")

        elif choice == "3":
            old = input("Current name: ")
            new = input("New name: ")
            df = df.rename(columns={old: new})
            print(f"Renamed '{old}' → '{new}'.")

        elif choice == "4":
            col = input("Column: ")
            row = int(input("Row index (0-based): "))
            new_val = input("New value: ")
            df.at[row, col] = new_val
            print(f"Set {col}[{row}] = '{new_val}'.")

        elif choice == "5":
            print(df.head(20))

        elif choice == "6":
            output = file.with_name(f"edited_{file.name}")
            if file.suffix == ".xlsx":
                df.to_excel(output, index=False)
            else:
                df.to_csv(output, index=False)
            print(f"Saved: {output}")
            break

        elif choice == "0":
            print("Exited without saving.")
            break

        else:
            print("Invalid option.")

    return df
