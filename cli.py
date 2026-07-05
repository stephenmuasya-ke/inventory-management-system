import requests

BASE_URL = "http://127.0.0.1:5000"


def view_inventory():
    response = requests.get(f"{BASE_URL}/inventory")
    print(response.json())


def view_item():
    item_id = input("Enter item ID: ")

    response = requests.get(f"{BASE_URL}/inventory/{item_id}")
    print(response.json())


def add_item():
    barcode = input("Barcode: ")
    product_name = input("Product Name: ")
    brand = input("Brand: ")
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))

    data = {
        "barcode": barcode,
        "product_name": product_name,
        "brand": brand,
        "price": price,
        "quantity": quantity
    }

    response = requests.post(f"{BASE_URL}/inventory", json=data)
    print(response.json())


def update_item():
    item_id = input("Enter item ID to update: ")

    data = {}

    product_name = input("New Product Name (leave blank to skip): ")
    if product_name:
        data["product_name"] = product_name

    brand = input("New Brand (leave blank to skip): ")
    if brand:
        data["brand"] = brand

    price = input("New Price (leave blank to skip): ")
    if price:
        data["price"] = float(price)

    quantity = input("New Quantity (leave blank to skip): ")
    if quantity:
        data["quantity"] = int(quantity)

    response = requests.patch(f"{BASE_URL}/inventory/{item_id}", json=data)
    print(response.json())


def delete_item():
    item_id = input("Enter item ID to delete: ")

    response = requests.delete(f"{BASE_URL}/inventory/{item_id}")
    print(response.json())


def search_product():
    barcode = input("Enter barcode: ")

    response = requests.get(f"{BASE_URL}/search/{barcode}")
    print(response.json())


def menu():
    while True:
        print("\n===== Inventory Management System =====")
        print("1. View Inventory")
        print("2. View Item")
        print("3. Add Item")
        print("4. Update Item")
        print("5. Delete Item")
        print("6. Search Product (OpenFoodFacts)")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            view_inventory()

        elif choice == "2":
            view_item()

        elif choice == "3":
            add_item()

        elif choice == "4":
            update_item()

        elif choice == "5":
            delete_item()

        elif choice == "6":
            search_product()

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    menu()