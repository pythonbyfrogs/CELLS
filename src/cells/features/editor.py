
from ..importer import *
from ..main import edit


def editor():
    file = Path(edit()).expanduser()

    if not file.exists():
        raise FileNotFoundError(f"File not found: {file}")

    if not file.is_file():
        raise ValueError(f"Path is not a file: {file}")

    suffix = file.suffix.lower()

    if suffix == ".xlsx":
        df = pd.read_excel(file)
    elif suffix == ".csv":
        df = pd.read_csv(file)
    else:
        raise ValueError(f"Unsupported extension: {suffix}")

    if df.empty:
        raise ValueError("The spreadsheet has no data.")

    # ---- Editor ----


    while True:
        print("\n== CELLS Editor ==")
        print("[1] Remove row")
        print("[2] Remove column")
        print("[3] Rename column")
        print("[4] Change cell value")
        print("[5] Preview")
        print("[6] Save & Exit")
        print("[0] Exit without saving")

        choice = input("\n> ").strip()

        # Rm row
        if choice == "1":
            try:
                idx = int(input("Row index (0-based): "))

                if idx not in df.index:
                    print("Invalid row index.")
                    continue

                df = df.drop(index=idx).reset_index(drop=True)
                print(f"Row {idx} removed.")

            except ValueError:
                print("Enter a valid integer.")

        # Rm column
        elif choice == "2":
            col = input("Column name: ").strip()

            if col not in df.columns:
                print("Column not found.")
                continue

            df = df.drop(columns=[col])
            print(f"Column '{col}' removed.")

        # Rename column
        elif choice == "3":
            old = input("Current collumn name: ").strip()
            new = input("New name: ").strip()

            if old not in df.columns:
                print("Column not found.")
                continue

            if not new:
                print("New name cannot be empty.")
                continue

            if new in df.columns and new != old:
                print("That column name already exists.")
                continue

            df = df.rename(columns={old: new})
            print(f"Renamed '{old}' to '{new}'.")

        # Change cell value
        elif choice == "4":
            col = input("Column: ").strip()

            if col not in df.columns:
                print("Column not found.")
                continue

            try:
                row = int(input("Row index (0-based): "))

                if row not in df.index:
                    print("Invalid row index.")
                    continue

                new_val = input("New value: ")
                df.at[row, col] = new_val

                print(f"Updated {col}[{row}].")

            except ValueError:
                print("Enter a valid integer.")

        # Read
        elif choice == "5":
            print("\n", df.head(20).to_string(index=False))

        # Save & Quit
        elif choice == "6":
            output = file.with_name(f"edited_{file.name}")
            counter = 1

            while output.exists():
                output = file.with_name(
                    f"edited_{file.stem}_{counter}{suffix}"
                )
                counter += 1

            if suffix == ".xlsx":
                df.to_excel(output, index=False)
            else:
                df.to_csv(output, index=False)

            print(f"Saved: {output}")
            break

        # Quit
        elif choice == "0":
            print("Exited without saving.")
            break

        # How can someone just enter a wrong number?
        else:
            print("Invalid option.")

    return df
