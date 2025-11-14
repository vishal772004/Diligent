"""
Utility script to load the synthetic e-commerce CSV datasets into a SQLite DB.

The script reads the five CSV files found in `../data` and populates a SQLite
database named `ecommerce.db` using appropriately structured tables.
"""

from __future__ import annotations

import csv
import sqlite3
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Tuple

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR.parent / "data"
DB_PATH = BASE_DIR.parent / "ecommerce.db"

Connection = sqlite3.Connection

TABLE_SCHEMAS = {
    "customers": """
        CREATE TABLE IF NOT EXISTS customers (
            customer_id TEXT PRIMARY KEY,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT,
            city TEXT,
            state TEXT,
            postal_code TEXT,
            country TEXT,
            signup_date TEXT,
            loyalty_tier TEXT,
            marketing_opt_in TEXT
        )
    """,
    "orders": """
        CREATE TABLE IF NOT EXISTS orders (
            order_id TEXT PRIMARY KEY,
            customer_id TEXT NOT NULL,
            order_date TEXT,
            status TEXT,
            shipping_method TEXT,
            shipping_cost REAL,
            subtotal REAL,
            discount REAL,
            tax REAL,
            total REAL,
            shipping_address TEXT,
            shipping_city TEXT,
            shipping_state TEXT,
            shipping_postal_code TEXT,
            shipping_country TEXT,
            currency TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        )
    """,
    "order_items": """
        CREATE TABLE IF NOT EXISTS order_items (
            order_item_id TEXT PRIMARY KEY,
            order_id TEXT NOT NULL,
            product_id TEXT NOT NULL,
            quantity INTEGER,
            unit_price REAL,
            line_total REAL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
    """,
    "products": """
        CREATE TABLE IF NOT EXISTS products (
            product_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT,
            price REAL,
            cost REAL,
            sku TEXT,
            stock_quantity INTEGER,
            active TEXT,
            created_at TEXT,
            supplier TEXT
        )
    """,
    "payments": """
        CREATE TABLE IF NOT EXISTS payments (
            payment_id TEXT PRIMARY KEY,
            order_id TEXT NOT NULL,
            payment_date TEXT,
            amount REAL,
            payment_method TEXT,
            payment_status TEXT,
            transaction_id TEXT,
            currency TEXT,
            FOREIGN KEY (order_id) REFERENCES orders(order_id)
        )
    """,
}

CSV_CONFIG: Dict[str, Dict[str, Any]] = {
    # Load dimension tables first to satisfy downstream FK dependencies
    "customers": {
        "file": DATA_DIR / "customers.csv",
        "converters": {
            "signup_date": str,
        },
    },
    "products": {
        "file": DATA_DIR / "products.csv",
        "converters": {
            "price": float,
            "cost": float,
            "stock_quantity": int,
        },
    },
    "orders": {
        "file": DATA_DIR / "orders.csv",
        "converters": {
            "shipping_cost": float,
            "subtotal": float,
            "discount": float,
            "tax": float,
            "total": float,
        },
    },
    "order_items": {
        "file": DATA_DIR / "order_items.csv",
        "converters": {
            "quantity": int,
            "unit_price": float,
            "line_total": float,
        },
    },
    "payments": {
        "file": DATA_DIR / "payments.csv",
        "converters": {
            "amount": float,
        },
    },
}


def convert_value(value: str, converter: Callable[[str], Any] | None) -> Any:
    if value == "":
        return None
    if converter is None:
        return value
    return converter(value)


def infer_insert_statement(table: str, columns: Iterable[str]) -> Tuple[str, List[str]]:
    col_list = list(columns)
    placeholders = ", ".join(["?"] * len(col_list))
    column_clause = ", ".join(col_list)
    sql = f"INSERT OR REPLACE INTO {table} ({column_clause}) VALUES ({placeholders})"
    return sql, col_list


def load_csv_into_table(conn: Connection, table: str, csv_path: Path, converters: Dict[str, Callable[[str], Any]]) -> None:
    with csv_path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        sql, column_order = infer_insert_statement(table, reader.fieldnames or [])
        rows = []
        for row in reader:
            converted = [
                convert_value(row[column], converters.get(column))
                for column in column_order
            ]
            rows.append(converted)

    if not rows:
        return

    conn.executemany(sql, rows)


def initialize_database(conn: Connection) -> None:
    for ddl in TABLE_SCHEMAS.values():
        conn.execute(ddl)
    conn.commit()


def main() -> None:
    if not DATA_DIR.exists():
        raise FileNotFoundError(f"Data directory not found: {DATA_DIR}")

    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    try:
        initialize_database(conn)
        for table_name, config in CSV_CONFIG.items():
            print(f"Loading {table_name}...")
            load_csv_into_table(
                conn,
                table_name,
                config["file"],
                config.get("converters", {}),
            )
        conn.commit()
        print(f"Data successfully loaded into {DB_PATH}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()

