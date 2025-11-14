from pathlib import Path
import sqlite3

import pandas as pd


def load_csv_to_sqlite(csv_path: Path, connection: sqlite3.Connection, table_name: str) -> None:
    """Load a CSV file into a SQLite table, replacing the table if it exists."""
    df = pd.read_csv(csv_path)
    df.to_sql(table_name, connection, if_exists="replace", index=False)


def main() -> None:
    project_root = Path(__file__).parent
    data_dir = project_root / "data"

    csv_mappings = {
        "customers.csv": "customers",
        "products.csv": "products",
        "orders.csv": "orders",
        "order_items.csv": "order_items",
        "payments.csv": "payments",
    }

    missing_files = [filename for filename in csv_mappings if not (data_dir / filename).exists()]
    if missing_files:
        raise FileNotFoundError(f"Missing CSV files in data directory: {', '.join(missing_files)}")

    db_path = project_root / "ecom.db"
    with sqlite3.connect(db_path) as conn:
        for csv_filename, table_name in csv_mappings.items():
            csv_path = data_dir / csv_filename
            load_csv_to_sqlite(csv_path, conn, table_name)
        conn.commit()


if __name__ == "__main__":
    main()

