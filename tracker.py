import csv
from pathlib import Path

filename = Path("products.csv")

product_name = input("Product name: ").strip()
price_text = input("Current price: ").strip()
in_stock = input("Is it in stock? (yes/no): ").strip().lower()

try:
    price = float(price_text)
    if price < 0:
        raise ValueError
except ValueError:
    print("Please enter a valid price, such as 49.99.")
    raise SystemExit(1)

if in_stock not in {"yes", "no"}:
    print("Please answer yes or no for stock status.")
    raise SystemExit(1)

file_exists = filename.exists()

with filename.open("a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    if not file_exists:
        writer.writerow(["product_name", "price", "in_stock"])
    writer.writerow([product_name, price, in_stock])

print(f"Saved {product_name} to {filename}")
