"""
generate_orders.py

Creates realistic e-commerce order data for local development/testing.
This simulates a transactional source system.

Output:
    data/orders.csv
"""

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path


OUTPUT_PATH = Path("data")
OUTPUT_FILE = OUTPUT_PATH / "orders.csv"

PRODUCTS = [
    "Shoes", "Laptop", "Phone", "Watch",
    "Headphones", "Backpack", "Keyboard"
]


def generate_orders(n_rows: int = 10_000) -> list:
    """Generate fake order records."""
    records = []

    now = datetime.now()

    for i in range(1, n_rows + 1):
        records.append([
            i,
            random.randint(1000, 1100),  # customer_id
            random.choice(PRODUCTS),
            random.randint(500, 5000),
            (now - timedelta(seconds=i)).strftime("%Y-%m-%d %H:%M:%S")
        ])

    return records


def write_csv(rows: list) -> None:
    """Write records to CSV file."""
    OUTPUT_PATH.mkdir(exist_ok=True)

    with open(OUTPUT_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            ["order_id", "customer_id", "product", "price", "timestamp"]
        )
        writer.writerows(rows)


def main():
    print("Generating sample orders...")
    rows = generate_orders()
    write_csv(rows)
    print(f"Done. File created at {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
