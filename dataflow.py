
from pathlib import Path
import argparse
import pandas as pd


def load_csv(file_path: Path) -> pd.DataFrame:
    """Load a CSV file into a pandas DataFrame."""

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if file_path.suffix.lower() != ".csv":
        raise ValueError("Please provide a CSV file.")

    try:
        return pd.read_csv(file_path)
    except pd.errors.EmptyDataError as error:
        raise ValueError("The CSV file is empty.") from error


def inspect_dataset(data: pd.DataFrame) -> None:
    """Display a basic data quality report."""

    print("\n========== DATAFLOW LITE ==========")
    print("        DATA QUALITY REPORT")
    print("===================================")

    print(f"\nTotal rows: {len(data)}")
    print(f"Total columns: {len(data.columns)}")

    print("\nColumn names:")
    for column in data.columns:
        print(f"- {column}")

    print("\nData types:")
    print(data.dtypes)

    print("\nMissing values:")
    missing = data.isna().sum()

    if missing.sum() == 0:
        print("No missing values found.")
    else:
        print(missing[missing > 0])

    duplicates = data.duplicated().sum()
    print(f"\nDuplicate rows: {duplicates}")

    print("\n===================================")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Inspect CSV files and generate a data quality report."
    )
    parser.add_argument("file", type=Path, help="Path to the CSV file")
    args = parser.parse_args()

    try:
        dataset = load_csv(args.file)
        inspect_dataset(dataset)
    except (FileNotFoundError, ValueError, pd.errors.ParserError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
