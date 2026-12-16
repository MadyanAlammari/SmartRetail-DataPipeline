import pandas as pd
from .config import RAW_DATA_PATH, SCHEMA

def extract_data(raw_path=RAW_DATA_PATH):
    missing = [name + '.csv' for name in SCHEMA if not (raw_path / (name + '.csv')).is_file()]
    if missing:
        raise FileNotFoundError('Missing retail input files: ' + ', '.join(missing))
    return {name: pd.read_csv(raw_path / (name + '.csv')) for name in SCHEMA}
