# Generate Synthetic E-Commerce Data

Create high-quality synthetic commerce datasets, load them into SQLite, and produce reproducible sales reports. The project is useful for demos, prototyping analytics pipelines, or practicing SQL on a realistic retail schema—all without sharing sensitive customer information.

## Project Structure

- `scripts/generate_synthetic_ecommerce_data.py` – builds CSVs for customers, products, orders, order items, and payments using configurable random generators.
- `scripts/load_csv_to_sqlite.py` – creates the `ecommerce.db` database and bulk-loads the CSVs.
- `scripts/run_sales_report.py` – executes the SQL in `reports/sales_report.sql` and saves the output to `reports/sales_report.csv`.
- `data/` – synthetic CSV exports (auto-created/overwritten).
- `reports/` – reusable SQL plus generated analytics outputs.
- `ecommerce.db` – SQLite database populated from the CSVs (generated).
- `Prompts.txt` – exploration ideas and dataset prompts you can extend.

## Requirements

- Python 3.10+ (standard library only; no third-party dependencies).
- SQLite 3 (bundled with Python on most platforms).

Optional but recommended:

- `python -m venv .venv && .venv\Scripts\activate` (Windows) or `source .venv/bin/activate` (macOS/Linux) to isolate dependencies, even though the project uses stdlib only.

## Quick Start

1. **Generate CSV datasets**
   ```bash
   python scripts/generate_synthetic_ecommerce_data.py
   ```
   This populates `data/customers.csv`, `data/products.csv`, `data/orders.csv`, `data/order_items.csv`, and `data/payments.csv`.

2. **Load CSVs into SQLite**
   ```bash
   python scripts/load_csv_to_sqlite.py
   ```
   The script builds tables (with FK constraints) and imports all rows into `ecommerce.db`.

3. **Run the consolidated sales report**
   ```bash
   python scripts/run_sales_report.py
   ```
   The SQL in `reports/sales_report.sql` joins customers, orders, order items, products, and aggregated payments, then writes `reports/sales_report.csv`. The script prints how many rows were exported.

## Data Model Highlights

| Table        | Key Columns                              | Notes |
|--------------|-------------------------------------------|-------|
| `customers`  | `customer_id`, `first_name`, `loyalty_tier` | Includes geography, signup date, and opt-in flag. |
| `products`   | `product_id`, `name`, `category`, `price` | Also carries SKU, supplier, stock qty, and active flag. |
| `orders`     | `order_id`, `customer_id`, `status`, `total` | Stores shipping details, taxes, discounts, and currency. |
| `order_items`| `order_item_id`, `order_id`, `product_id` | Captures per-line quantity, unit price, and line total. |
| `payments`   | `payment_id`, `order_id`, `amount`, `payment_status` | Supports multiple payment methods/statuses per order. |

The schema mirrors a typical retail star model, making it easy to extend with new fact tables or dimensional attributes.

## Customization Tips

- **Adjust volumes**: Pass different `count` arguments to `generate_customers`, `generate_products`, or `generate_orders` inside `generate_synthetic_ecommerce_data.py`.
- **Add business rules**: Introduce new fields (e.g., promotions, returns) and update both the CSV writer and the SQLite schema in `load_csv_to_sqlite.py`.
- **Create new analytics**: Drop additional SQL scripts in `reports/` and point custom Python runners at them, following the `run_sales_report.py` pattern.
- **Change randomness**: Modify the seeded attributes (names, cities, product vocab, loyalty tiers) to fit your scenario or locale.

## Troubleshooting

- **No CSV files created**: Ensure you run the generator from the repository root so the relative `data/` path resolves correctly.
- **SQLite foreign key errors**: Delete `ecommerce.db` and re-run the load script after regenerating CSVs to keep tables in sync.
- **Empty reports**: Confirm `ecommerce.db` exists and contains data by querying it with `sqlite3 ecommerce.db ".tables"` before running report scripts.

Happy experimenting!

