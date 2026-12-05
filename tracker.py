def show_menu():
    print("Automated Price and Inventory Tracker")
    print("1. Add a product")
    print("2. View saved products")
    print("3. Exit")


def main():
    show_menu()
    choice = input("Choose an option: ")

    if choice == "3":
        print("Goodbye!")
    else:
        print("That option is not ready yet.")


if __name__ == "__main__":
    main()
