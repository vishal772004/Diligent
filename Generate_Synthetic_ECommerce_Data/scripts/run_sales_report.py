"""
Run the consolidated sales report query and persist the results to disk.
"""

from __future__ import annotations

import csv
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "ecommerce.db"
REPORTS_DIR = BASE_DIR / "reports"
SQL_PATH = REPORTS_DIR / "sales_report.sql"
OUTPUT_CSV = REPORTS_DIR / "sales_report.csv"


def load_query() -> str:
    return SQL_PATH.read_text(encoding="utf-8")


def fetch_sales_report(query: str) -> list[sqlite3.Row]:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        return conn.execute(query).fetchall()
    finally:
        conn.close()


def write_csv(rows: list[sqlite3.Row]) -> None:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    if not rows:
        OUTPUT_CSV.write_text("customer_name,product_name,quantity,price,total_amount_paid,order_date\n", encoding="utf-8")
        return

    headers = rows[0].keys()
    with OUTPUT_CSV.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=headers)
        writer.writeheader()
        for row in rows:
            writer.writerow(dict(row))


def main() -> None:
    query = load_query()
    rows = fetch_sales_report(query)
    write_csv(rows)
    print(f"Wrote {len(rows)} rows to {OUTPUT_CSV}")


if __name__ == "__main__":
    main()

