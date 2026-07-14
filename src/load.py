from pathlib import Path
import sqlite3

DATABASE_PATH = Path("database")
# print(DATABASE_PATH)
DATABASE_PATH.mkdir(parents=True, exist_ok=True)

DB_FILE = DATABASE_PATH / "smart_retail.db"
# print(DB_FILE)
def load_to_sqlite(datasets):

    conn = sqlite3.connect(DB_FILE)

    for table_name, df in datasets.items():

        df.to_sql(
            table_name,
            conn,
            if_exists="replace",
            index=False
        )

        print(f"✓ Loaded {table_name}")

    conn.commit()
    conn.close()

    print(f"\nDatabase saved at:\n{DB_FILE.resolve()}")