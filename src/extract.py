from pathlib import Path
import pandas as pd

RAW_DATA_PATH = Path("data/raw")


def extract_data():
    """
    Extract all CSV files from data/raw folder
    and return them as a dictionary of DataFrames.
    """

    datasets = {}

    csv_files = RAW_DATA_PATH.glob("*.csv")

    print("\nStarting Data Extraction...\n")

    for file_path in csv_files:

        table_name = file_path.stem

        datasets[table_name] = pd.read_csv(file_path)

        print(f"✓ Loaded {file_path.name}")

    print(f"\nTotal Tables Loaded: {len(datasets)}")

    return datasets