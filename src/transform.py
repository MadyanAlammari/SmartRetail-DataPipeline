import json
import pandas as pd
from .config import PROCESSED_PATH, SCHEMA
from .validate import validate_data

def transform_data(datasets, processed_path=PROCESSED_PATH):
    profile = validate_data(datasets)
    cleaned = {}
    for name, columns in SCHEMA.items():
        df = datasets[name][columns].copy().drop_duplicates()
        numeric = [c for c in columns if c.endswith('_id') or c in ['quantity', 'price']]
        for column in numeric:
            df[column] = pd.to_numeric(df[column], errors='coerce')
            if column.endswith('_id') or column == 'quantity':
                df.loc[df[column].mod(1).ne(0), column] = float('nan')
            df.loc[df[column].le(0), column] = float('nan')
        for column in [c for c in columns if c.endswith('_date')]:
            df[column] = pd.to_datetime(df[column], errors='coerce').dt.strftime('%Y-%m-%d')
        df = df.dropna(subset=columns)
        key = columns[0]
        if df[key].duplicated().any():
            raise ValueError(name + ': conflicting rows for primary key ' + key)
        for column in numeric:
            if column != 'price':
                df[column] = df[column].astype('int64')
        cleaned[name] = df
    orders = cleaned['orders']
    valid_orders = orders.customer_id.isin(cleaned['customers'].customer_id) & orders.product_id.isin(cleaned['products'].product_id)
    profile['orders']['orphan_rows_removed'] = int((~valid_orders).sum())
    cleaned['orders'] = orders[valid_orders].sort_values('order_date').copy()
    returns = cleaned['returns']
    valid_returns = returns.order_id.isin(cleaned['orders'].order_id)
    profile['returns']['orphan_rows_removed'] = int((~valid_returns).sum())
    cleaned['returns'] = returns[valid_returns].copy()
    processed_path.mkdir(parents=True, exist_ok=True)
    for name, df in cleaned.items():
        profile[name]['output_rows'] = len(df)
        profile[name]['rows_removed'] = profile[name]['rows'] - len(df)
        df.to_csv(processed_path / (name + '.csv'), index=False)
    (processed_path / 'quality_report.json').write_text(json.dumps(profile, indent=2), encoding='utf-8')
    return cleaned
