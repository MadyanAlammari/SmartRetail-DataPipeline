from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_PATH = ROOT / 'data' / 'raw'
PROCESSED_PATH = ROOT / 'data' / 'processed'
DB_FILE = ROOT / 'database' / 'smart_retail.db'
SQL_PATH = ROOT / 'sql'
SCHEMA = {
 'customers': ['customer_id', 'full_name', 'email', 'city', 'gender', 'registration_date'],
 'products': ['product_id', 'product_name', 'category', 'price'],
 'orders': ['order_id', 'customer_id', 'product_id', 'quantity', 'order_date'],
 'returns': ['return_id', 'order_id', 'reason'],
}
