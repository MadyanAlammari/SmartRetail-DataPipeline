"""Publish an all-or-nothing SQLite snapshot with keys, checks, foreign keys and views."""
import os
import sqlite3
import tempfile
from pathlib import Path
from .config import DB_FILE, SQL_PATH, SCHEMA

DDL = '''
CREATE TABLE customers (customer_id INTEGER PRIMARY KEY, full_name TEXT NOT NULL,
 email TEXT NOT NULL, city TEXT NOT NULL, gender TEXT NOT NULL, registration_date TEXT NOT NULL);
CREATE TABLE products (product_id INTEGER PRIMARY KEY, product_name TEXT NOT NULL,
 category TEXT NOT NULL, price REAL NOT NULL CHECK(price > 0));
CREATE TABLE orders (order_id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customers,
 product_id INTEGER NOT NULL REFERENCES products, quantity INTEGER NOT NULL CHECK(quantity > 0), order_date TEXT NOT NULL);
CREATE TABLE returns (return_id INTEGER PRIMARY KEY, order_id INTEGER NOT NULL REFERENCES orders, reason TEXT NOT NULL);
CREATE INDEX idx_orders_date ON orders(order_date);
CREATE INDEX idx_orders_customer ON orders(customer_id);
CREATE INDEX idx_orders_product ON orders(product_id);
'''

def load_to_sqlite(datasets, db_file=DB_FILE):
    db_file = Path(db_file)
    db_file.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(suffix='.db', dir=db_file.parent)
    os.close(fd)
    try:
        conn = sqlite3.connect(temporary)
        try:
            conn.execute('PRAGMA foreign_keys = ON')
            conn.executescript(DDL)
            for name, columns in SCHEMA.items():
                placeholders = ','.join('?' for _ in columns)
                records = datasets[name][columns].itertuples(index=False, name=None)
                conn.executemany(f'INSERT INTO {name} ({",".join(columns)}) VALUES ({placeholders})', records)
            conn.executescript((SQL_PATH / 'views.sql').read_text(encoding='utf-8-sig'))
            if conn.execute('PRAGMA foreign_key_check').fetchall():
                raise ValueError('Foreign-key validation failed')
        finally:
            conn.close()
        os.replace(temporary, db_file)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
    print(f'Database snapshot saved: {db_file}')
