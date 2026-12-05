def show_menu():
    print("\nAutomated Price and Inventory Tracker")
    print("1. Add a product")
    print("2. View saved products")
    print("3. Exit")


def add_product():
    name = input("Product name: ").strip()

    if not name:
        print("Please enter a product name.")
        return

    price_text = input("Product price: ").strip()

    try:
        price = float(price_text)
        if price < 0:
            raise ValueError
    except ValueError:
        print("Enter a valid price, such as 19.99.")
        return

    print(f"Product: {name}")
    print(f"Price: {price:.2f}")


def main():
    show_menu()
    choice = input("Choose an option: ").strip()

    if choice == "1":
        add_product()
    elif choice == "3":
        print("Goodbye!")
    else:
        print("That option is not ready yet.")


if __name__ == "__main__":
    main()
