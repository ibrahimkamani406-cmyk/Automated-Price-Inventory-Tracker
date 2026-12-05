import csv
from pathlib import Path

filename = Path("products.csv")

if not filename.exists():
    print("No products saved yet. Run tracker.py first.")
else:
    with filename.open(newline="", encoding="utf-8") as file:
        for product in csv.DictReader(file):
            print(
                f"{product['product_name']} — "
                f"{product['price']} — "
                f"{product['in_stock']}"
            )
