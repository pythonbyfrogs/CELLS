
from ..importer import *
from ..main import edit


def editor(file=None):
    if file is None:
        file = edit()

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

                if idx < 0 or idx not in df.index:
                    print(f"Invalid index. Available range: 0-{len(df) - 1}.")
                    continue

                df = df.drop(index=idx).reset_index(drop=True)
                print(f"Row {idx} removed.")

            except ValueError:
                print("Enter a valid integer.")

        # Rm column
        elif choice == "2":
            col = input("Column name: ").strip()

            if not col:
                print("Column name cannot be empty.")
                continue

            if col not in df.columns:
                print(f"Column '{col}' not found.")
                print(f"Available columns: {', '.join(map(str, df.columns))}")
                continue

            df = df.drop(columns=[col])
            print(f"Column '{col}' removed.")

        # Rename column
        elif choice == "3":
            old = input("Current column name: ").strip()
            new = input("New name: ").strip()

            if old not in df.columns:
                print(f"Column '{old}' not found.")
                print(f"Available columns: {', '.join(map(str, df.columns))}")
                continue

            if not new:
                print("New name cannot be empty.")
                continue

            if new in df.columns and new != old:
                print(f"Column '{new}' already exists.")
                continue

            df = df.rename(columns={old: new})
            print(f"Renamed '{old}' to '{new}'.")

        # Change cell value
        elif choice == "4":
            col = input("Column: ").strip()

            if col not in df.columns:
                print(f"Column '{col}' not found.")
                print(f"Available columns: {', '.join(map(str, df.columns))}")
                continue

            try:
                row = int(input("Row index (0-based): "))

                if row < 0 or row not in df.index:
                    print(f"Invalid index. Available range: 0-{len(df) - 1}.")
                    continue

                new_val = input("New value: ")
                df.at[row, col] = new_val

                print(f"Updated {col}[{row}].")

            except ValueError:
                print("Enter a valid integer.")

        # Read
        elif choice == "5":
            print("\n== Spreadsheet Preview ==")
            print("Row indexes are 0-based.\n")

            preview = df.head(20).copy()
            preview.index.name = "Index"

            print(preview.to_string())

            if len(df) > 20:
                print(f"\nShowing 20 of {len(df)} rows.")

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
