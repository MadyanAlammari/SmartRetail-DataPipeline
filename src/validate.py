"""Schema checks and a machine-readable quality profile; dirty source rows are cleaned later."""
from .config import SCHEMA

def validate_data(datasets):
    missing = set(SCHEMA) - set(datasets)
    if missing:
        raise ValueError('Missing datasets: ' + ', '.join(sorted(missing)))
    report = {}
    for name, columns in SCHEMA.items():
        df = datasets[name]
        absent = set(columns) - set(df.columns)
        if absent:
            raise ValueError(name + ': missing columns ' + ', '.join(sorted(absent)))
        report[name] = {'rows': len(df), 'exact_duplicate_rows': int(df.duplicated().sum()),
                        'missing_values': {k: int(v) for k, v in df.isna().sum().items()}}
    return report
