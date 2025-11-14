import csv
import random
from datetime import datetime, timedelta
from pathlib import Path


random.seed(42)

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)


def random_date(start: datetime, end: datetime) -> datetime:
    delta = end - start
    random_seconds = random.randint(0, int(delta.total_seconds()))
    return start + timedelta(seconds=random_seconds)


first_names = [
    "Olivia",
    "Liam",
    "Emma",
    "Noah",
    "Ava",
    "Elijah",
    "Sophia",
    "Lucas",
    "Isabella",
    "Mason",
    "Mia",
    "Ethan",
    "Amelia",
    "Logan",
    "Harper",
    "James",
    "Evelyn",
    "Benjamin",
    "Charlotte",
    "Henry",
]

last_names = [
    "Smith",
    "Johnson",
    "Martinez",
    "Brown",
    "Garcia",
    "Davis",
    "Miller",
    "Wilson",
    "Moore",
    "Taylor",
    "Anderson",
    "Thomas",
    "Jackson",
    "White",
    "Harris",
    "Martins",
    "Thompson",
    "Young",
    "Lee",
    "Walker",
]

email_domains = ["shopmail.com", "ecommail.com", "retailhub.net", "maildesk.org"]

cities = [
    ("Seattle", "WA", "98101", "USA"),
    ("San Francisco", "CA", "94105", "USA"),
    ("Austin", "TX", "73301", "USA"),
    ("Chicago", "IL", "60601", "USA"),
    ("Boston", "MA", "02108", "USA"),
    ("Denver", "CO", "80202", "USA"),
    ("Toronto", "ON", "M5H", "Canada"),
    ("Vancouver", "BC", "V5K", "Canada"),
    ("London", "LDN", "SW1A", "United Kingdom"),
    ("Manchester", "MAN", "M1", "United Kingdom"),
]

loyalty_tiers = ["Bronze", "Silver", "Gold", "Platinum"]

product_categories = [
    "Home & Kitchen",
    "Electronics",
    "Sports & Outdoors",
    "Beauty",
    "Toys & Games",
    "Office",
    "Automotive",
    "Pet Supplies",
    "Garden",
    "Apparel",
]

product_adjectives = [
    "Eco",
    "Premium",
    "Essential",
    "Advanced",
    "Smart",
    "Portable",
    "Classic",
    "Modern",
    "Ultra",
    "Compact",
]

product_nouns = [
    "Blender",
    "Speaker",
    "Backpack",
    "Headphones",
    "Lamp",
    "Camera",
    "Cookware Set",
    "Vacuum",
    "Desk",
    "Chair",
    "Monitor",
    "Keyboard",
    "Fitness Tracker",
    "Tent",
    "Grill",
]

order_statuses = ["Pending", "Processing", "Shipped", "Delivered", "Cancelled"]
shipping_methods = ["Standard", "Expedited", "Overnight", "Store Pickup"]
payment_methods = ["Credit Card", "Debit Card", "PayPal", "Apple Pay", "Google Pay"]
payment_statuses = ["Completed", "Pending", "Failed", "Refunded"]


def generate_customers(count: int = 100):
    customers = []
    for idx in range(1, count + 1):
        first = random.choice(first_names)
        last = random.choice(last_names)
        city, state, postal, country = random.choice(cities)
        domain = random.choice(email_domains)
        signup_date = random_date(datetime(2021, 1, 1), datetime(2024, 11, 1))
        customers.append(
            {
                "customer_id": f"CUST{idx:04d}",
                "first_name": first,
                "last_name": last,
                "email": f"{first.lower()}.{last.lower()}{random.randint(100, 999)}@{domain}",
                "phone": f"+1-555-{random.randint(200, 999)}-{random.randint(1000, 9999)}",
                "city": city,
                "state": state,
                "postal_code": postal,
                "country": country,
                "signup_date": signup_date.strftime("%Y-%m-%d"),
                "loyalty_tier": random.choices(
                    loyalty_tiers, weights=[0.45, 0.3, 0.2, 0.05]
                )[0],
                "marketing_opt_in": random.choice(["Yes", "No"]),
            }
        )
    return customers


def generate_products(count: int = 100):
    products = []
    for idx in range(1, count + 1):
        adjective = random.choice(product_adjectives)
        noun = random.choice(product_nouns)
        category = random.choice(product_categories)
        price = round(random.uniform(10.0, 350.0), 2)
        cost = round(price * random.uniform(0.45, 0.8), 2)
        products.append(
            {
                "product_id": f"PRD{idx:04d}",
                "name": f"{adjective} {noun}",
                "category": category,
                "price": price,
                "cost": cost,
                "sku": f"SKU-{idx:05d}",
                "stock_quantity": random.randint(0, 500),
                "active": random.choice(["Yes", "Yes", "Yes", "No"]),
                "created_at": random_date(
                    datetime(2020, 1, 1), datetime(2024, 11, 1)
                ).strftime("%Y-%m-%d"),
                "supplier": random.choice(
                    ["Northwind Partners", "Summit Wholesale", "Acme Supply", "Global Goods"]
                ),
            }
        )
    return products


def generate_orders(customers, products, count: int = 100):
    orders = []
    order_items = []
    payments = []
    for idx in range(1, count + 1):
        customer = random.choice(customers)
        city, state, postal, country = (
            customer["city"],
            customer["state"],
            customer["postal_code"],
            customer["country"],
        )
        order_date = random_date(datetime(2023, 1, 1), datetime(2024, 11, 1))
        product = random.choice(products)
        quantity = random.randint(1, 5)
        unit_price = product["price"]
        line_total = round(quantity * unit_price, 2)
        discount_rate = random.choice([0.0, 0.05, 0.1, 0.15])
        discount = round(line_total * discount_rate, 2)
        taxable_amount = line_total - discount
        tax_rate = random.choice([0.05, 0.06, 0.07, 0.08, 0.09])
        tax = round(taxable_amount * tax_rate, 2)
        shipping_cost = round(random.uniform(4.99, 24.99), 2)
        total = round(taxable_amount + tax + shipping_cost, 2)

        payment_status = random.choices(
            payment_statuses, weights=[0.75, 0.15, 0.03, 0.07]
        )[0]
        if payment_status in {"Completed", "Refunded"}:
            order_status = random.choice(order_statuses[1:4])
        elif payment_status == "Pending":
            order_status = "Pending"
        else:
            order_status = random.choice(["Pending", "Cancelled"])

        order_id = f"ORD{idx:04d}"
        orders.append(
            {
                "order_id": order_id,
                "customer_id": customer["customer_id"],
                "order_date": order_date.strftime("%Y-%m-%d"),
                "status": order_status,
                "shipping_method": random.choice(shipping_methods),
                "shipping_cost": shipping_cost,
                "subtotal": line_total,
                "discount": discount,
                "tax": tax,
                "total": total,
                "shipping_address": f"{random.randint(100, 9999)} {random.choice(['Oak', 'Maple', 'Pine', 'Cedar', 'Elm'])} St",
                "shipping_city": city,
                "shipping_state": state,
                "shipping_postal_code": postal,
                "shipping_country": country,
                "currency": "USD",
            }
        )

        order_items.append(
            {
                "order_item_id": f"OIT{idx:04d}",
                "order_id": order_id,
                "product_id": product["product_id"],
                "quantity": quantity,
                "unit_price": unit_price,
                "line_total": line_total,
            }
        )

        payments.append(
            {
                "payment_id": f"PAY{idx:04d}",
                "order_id": order_id,
                "payment_date": (order_date + timedelta(days=random.randint(0, 3))).strftime(
                    "%Y-%m-%d"
                ),
                "amount": total if payment_status != "Refunded" else 0.0,
                "payment_method": random.choice(payment_methods),
                "payment_status": payment_status,
                "transaction_id": f"TX-{random.randint(1_000_000_000, 9_999_999_999)}",
                "currency": "USD",
            }
        )

    return orders, order_items, payments


def write_csv(path: Path, fieldnames, rows):
    with path.open("w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main():
    customers = generate_customers()
    products = generate_products()
    orders, order_items, payments = generate_orders(customers, products)

    write_csv(
        DATA_DIR / "customers.csv",
        [
            "customer_id",
            "first_name",
            "last_name",
            "email",
            "phone",
            "city",
            "state",
            "postal_code",
            "country",
            "signup_date",
            "loyalty_tier",
            "marketing_opt_in",
        ],
        customers,
    )

    write_csv(
        DATA_DIR / "products.csv",
        [
            "product_id",
            "name",
            "category",
            "price",
            "cost",
            "sku",
            "stock_quantity",
            "active",
            "created_at",
            "supplier",
        ],
        products,
    )

    write_csv(
        DATA_DIR / "orders.csv",
        [
            "order_id",
            "customer_id",
            "order_date",
            "status",
            "shipping_method",
            "shipping_cost",
            "subtotal",
            "discount",
            "tax",
            "total",
            "shipping_address",
            "shipping_city",
            "shipping_state",
            "shipping_postal_code",
            "shipping_country",
            "currency",
        ],
        orders,
    )

    write_csv(
        DATA_DIR / "order_items.csv",
        [
            "order_item_id",
            "order_id",
            "product_id",
            "quantity",
            "unit_price",
            "line_total",
        ],
        order_items,
    )

    write_csv(
        DATA_DIR / "payments.csv",
        [
            "payment_id",
            "order_id",
            "payment_date",
            "amount",
            "payment_method",
            "payment_status",
            "transaction_id",
            "currency",
        ],
        payments,
    )


if __name__ == "__main__":
    main()

