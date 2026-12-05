import csv
from pathlib import Path

filename = Path("products.csv")
file_exists = filename.exists()

product_name = input("Product name: ")
price = input("Current price: ")
in_stock = input("Is it in stock? (yes/no): ")

with filename.open("a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    if not file_exists:
        writer.writerow(["product_name", "price", "in_stock"])

    writer.writerow([product_name, price, in_stock])

print(f"Saved {product_name} to {filename}")
