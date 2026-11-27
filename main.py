#THIS IS A BASIC AND EASY CRUD ABOUT A MUSIC INSTRUMENT STORE INVENTORY SYSTEM

import json
import os
from datetime import datetime

MIN_STOCK = 5
PRODUCTS_FILE = "products.json"
SALES_FILE = "sales_history.json"

DEFAULT_PRODUCTS = {
    "001": {
        "category": "piano",
        "name": "61-key piano",
        "price": 4000000,
        "quantity": 6,
        "brand": "yamaha",
    },
    "002": {
        "category": "piano",
        "name": "76-key piano",
        "price": 5000000,
        "quantity": 6,
        "brand": "yamaha",
    },
    "003": {
        "category": "piano",
        "name": "88-key piano",
        "price": 7500000,
        "quantity": 6,
        "brand": "yamaha",
    },
    "004": {
        "category": "piano",
        "name": "61-key piano",
        "price": 2000000,
        "quantity": 6,
        "brand": "casio",
    },
    "005": {
        "category": "piano",
        "name": "76-key piano",
        "price": 2500000,
        "quantity": 6,
        "brand": "casio",
    },
    "006": {
        "category": "piano",
        "name": "88-key piano",
        "price": 3750000,
        "quantity": 6,
        "brand": "casio",
    },
    "007": {
        "category": "guitar",
        "name": "acoustic guitar",
        "price": 4000000,
        "quantity": 6,
        "brand": "fender",
    },
    "008": {
        "category": "guitar",
        "name": "electric guitar",
        "price": 5000000,
        "quantity": 6,
        "brand": "fender",
    },
    "009": {
        "category": "guitar",
        "name": "acoustic guitar",
        "price": 2000000,
        "quantity": 6,
        "brand": "yamaha",
    },
    "010": {
        "category": "guitar",
        "name": "electric guitar",
        "price": 2500000,
        "quantity": 6,
        "brand": "yamaha",
    },
}

products = {}
sales_history = []


# JSON persistence helpers
def save_products():
    with open(PRODUCTS_FILE, "w", encoding="utf-8") as file:
        json.dump(products, file, indent=4, ensure_ascii=False)


def save_sales():
    with open(SALES_FILE, "w", encoding="utf-8") as file:
        json.dump(sales_history, file, indent=4, ensure_ascii=False)


def load_data():
    global products, sales_history

    if os.path.exists(PRODUCTS_FILE):
        with open(PRODUCTS_FILE, "r", encoding="utf-8") as file:
            products = json.load(file)
    else:
        products = DEFAULT_PRODUCTS.copy()
        save_products()

    if os.path.exists(SALES_FILE):
        with open(SALES_FILE, "r", encoding="utf-8") as file:
            sales_history = json.load(file)
    else:
        sales_history = []
        save_sales()


# Menu
def show_menu():
    print(
        "\n---------- MAIN MENU -----------\n"
        "1. Add a product\n"
        "2. Product details\n"
        "3. List all products\n"
        "4. Update a product\n"
        "5. Delete a product\n"
        "6. Record a sale\n"
        "7. View total sales\n"
        "8. View total sold products (by name)\n"
        "9. List products by category\n"
        "10. View best-selling product\n"
        "11. Exit"
    )


# Helper function for sales summary reports
def calculate_sales_summary_by_product():
    summary_by_product = {}
    for sale in sales_history:
        product_name = sale["name"]
        if product_name not in summary_by_product:
            summary_by_product[product_name] = {"quantity": 0, "total": 0}
        summary_by_product[product_name]["quantity"] += sale["quantity"]
        summary_by_product[product_name]["total"] += sale["total"]
    return summary_by_product


# OPTION #1: Add a product
def add_product():
    print("\n------------ ADD PRODUCT -------------")
    code = input("Enter product code: ").strip().upper()
    if code in products:
        print("ERROR: This code is already in use. Please choose another one.")
        return
    if code == "":
        print("ERROR: Please enter a product code to continue.")
        return

    name = input("Enter product name: ").strip().lower()
    if name == "":
        print("ERROR: Please enter a product name to continue.")
        return

    category = input("Enter product category: ").strip().lower()
    if category == "":
        print("ERROR: Please enter a product category to continue.")
        return

    brand = input("Enter product brand: ").strip().lower()

    try:
        price = float(input("Enter product price: "))
        quantity = int(input("Enter quantity to add: "))
    except ValueError:
        print("ERROR: Invalid price or quantity. Product was not added.")
        return

    if price <= 0:
        print("ERROR: Price must be greater than 0.")
        return
    if quantity < 0:
        print("ERROR: Quantity cannot be negative.")
        return

    products[code] = {
        "name": name,
        "category": category,
        "brand": brand,
        "price": price,
        "quantity": quantity,
    }
    save_products()
    print(f"Product with code {code} added successfully.")


# OPTION #2: Product details
def show_product_details():
    print("\n------------- PRODUCT DETAILS --------------")
    code = input("Enter product code: ").strip().upper()
    if code not in products:
        print("Product does not exist.")
        return

    product = products[code]
    print(f"Code: {code}")
    print(f"Name: {product['name']}")
    print(f"Category: {product['category']}")
    print(f"Brand: {product['brand']}")
    print(f"Price: ${product['price']:,.0f}")
    print(f"Quantity: {product['quantity']}")
    if int(product["quantity"]) <= MIN_STOCK:
        print("LOW STOCK")


# OPTION #3: List all products
def list_inventory():
    print("\n------------- INVENTORY LIST -------------")
    if len(products) == 0:
        print("No products available.")
        return

    total_inventory_value = 0
    low_stock_items = []

    for code, product in products.items():
        subtotal = product["price"] * product["quantity"]
        total_inventory_value += subtotal
        line = (
            f"{code}  |  {product['name']}   |  category: {product['category']}   |  {product['brand']}   |  "
            f"price: ${product['price']:,.0f}   |  "
            f"quantity: {product['quantity']}    |    "
            f"subtotal: ${subtotal:,.0f}   |   "
        )
        if product["quantity"] <= MIN_STOCK:
            line += "<<<<< LOW STOCK >>>>>"
            low_stock_items.append(line)
        print(line)

    print(f"\nTotal inventory value: ${total_inventory_value:,.0f}")

    if low_stock_items:
        print(f"\n*** ALERT: Items with low stock (minimum {MIN_STOCK} units) ***")
        for item in low_stock_items:
            print(f"  ! {item}")


# OPTION #4: Update a product
def update_product():
    print("\n------------- UPDATE PRODUCT -------------")
    code = input("Enter the product code to update: ").strip().upper()
    if code not in products:
        print("Product does not exist.")
        return

    product = products[code]
    print(f"Code: {code}")
    print(f"Name: {product['name']}")
    print(f"Category: {product['category']}")
    print(f"Brand: {product['brand']}")
    print(f"Price: ${product['price']:,.0f}")
    print(f"Quantity: {product['quantity']}")
    print("\nEnter new values (leave blank to keep the current value):")

    new_name = input("New name: ").strip().lower()
    new_category = input("New category: ").strip().lower()
    new_brand = input("New brand: ").strip().lower()

    try:
        new_price_input = input("New price: ").strip()
        new_price = float(new_price_input) if new_price_input else product["price"]

        new_quantity_input = input("New quantity: ").strip()
        new_quantity = int(new_quantity_input) if new_quantity_input else product["quantity"]

        if new_price <= 0:
            print("ERROR: Price must be greater than 0.")
            return
        if new_quantity < 0:
            print("ERROR: Quantity cannot be negative.")
            return
    except ValueError:
        print("ERROR: Invalid price or quantity. Changes were not applied.")
        return

    products[code]["name"] = new_name if new_name else product["name"]
    products[code]["category"] = new_category if new_category else product["category"]
    products[code]["brand"] = new_brand if new_brand else product["brand"]
    products[code]["price"] = new_price
    products[code]["quantity"] = new_quantity

    save_products()
    print(f"Product {code} - {products[code]['name']} updated successfully.")


# OPTION #5: Delete a product
def delete_product():
    print("\n------------- DELETE PRODUCT -------------")
    code = input("Enter the product code to delete: ").strip().upper()
    if code not in products:
        print("Product does not exist.")
        return

    confirm = input(f"Are you sure you want to delete {products[code]['name']}? (y/n): ").strip().lower()
    if confirm == "y":
        deleted = products.pop(code)
        save_products()
        print(f"Product {code} - {deleted['name']} removed from inventory.")
    else:
        print("Operation cancelled.")


# OPTION #6: Record a sale
def record_sale():
    print("\n--- Record Sale ---")
    code = input("Sold product code: ").strip().upper()
    if code not in products:
        print(f"No product exists with code {code}.")
        return

    try:
        quantity = int(input("Quantity sold: "))
    except ValueError:
        print("Invalid quantity.")
        return

    if quantity <= 0:
        print("Quantity must be greater than zero.")
    elif quantity > products[code]["quantity"]:
        print(f"Insufficient stock. Only {products[code]['quantity']} units available.")
    else:
        products[code]["quantity"] -= quantity
        sale_total = quantity * products[code]["price"]
        print(
            f"Sale recorded: {quantity} x {products[code]['name']} "
            f"= ${sale_total:,.0f}"
        )
        print(f"Remaining stock: {products[code]['quantity']} units")
        if products[code]["quantity"] <= MIN_STOCK:
            print("*** ALERT: This product now has LOW STOCK ***")

        sales_history.append({
            "date": datetime.now().strftime("%d/%m/%Y"),
            "code": code,
            "name": products[code]["name"],
            "quantity": quantity,
            "total": sale_total,
        })
        save_products()
        save_sales()


# OPTION #7: View total sales
def view_total_sales():
    print("\n--- Total Sales ---")
    if len(sales_history) == 0:
        print("No sales have been recorded yet.")
        return

    today = datetime.now().strftime("%d/%m/%Y")
    today_total = 0
    today_count = 0
    overall_total = 0
    for sale in sales_history:
        overall_total += sale["total"]
        if sale["date"] == today:
            today_total += sale["total"]
            today_count += 1
    print(f"Today's sales ({today}): {today_count} sale(s) for ${today_total:,.0f}")
    print(f"Total cumulative sales: {len(sales_history)} sale(s) for ${overall_total:,.0f}")


# OPTION #8: View total sold products
def view_sold_products():
    print("\n--- Total Sold Products (by Name) ---")
    if len(sales_history) == 0:
        print("No sales have been recorded yet.")
        return

    summary_by_product = calculate_sales_summary_by_product()
    for product_name, data in summary_by_product.items():
        print(
            f"  {product_name}: {data['quantity']} unit(s) sold "
            f"- ${data['total']:,.0f}"
        )


# OPTION #9: List products by category
def list_by_category():
    print("\n--- Products by Category ---")
    if len(products) == 0:
        print("The inventory has no registered products.")
        return

    categories = sorted({data["category"] for data in products.values()})
    print("Available categories: " + ", ".join(categories))
    target_category = input("Category to check: ").strip().lower()

    found_count = 0
    for code, data in products.items():
        if data["category"] == target_category:
            found_count += 1
            line = (
                f"  {code} | {data['name']} ({data['brand']}) | "
                f"Price: ${data['price']:,.0f} | Quantity: {data['quantity']}"
            )
            if data["quantity"] <= MIN_STOCK:
                line += "  <<< LOW STOCK >>>"
            print(line)

    if found_count == 0:
        print(f"No products found in category '{target_category}'.")
    else:
        print(f"\nTotal in category '{target_category}': {found_count} product(s).")


# OPTION #10: View best-selling product
def view_best_seller():
    print("\n--- Best-Selling Product ---")
    if len(sales_history) == 0:
        print("No sales have been recorded yet.")
        return

    summary_by_product = calculate_sales_summary_by_product()

    max_units = 0
    for product_name, data in summary_by_product.items():
        max_units = max(max_units, data["quantity"])

    best_sellers = []
    for product_name, data in summary_by_product.items():
        if data["quantity"] == max_units:
            best_sellers.append(product_name)

    if len(best_sellers) == 1:
        top_name = best_sellers[0]
        print(f"Best-selling product: {top_name}")
        print(f"  Units sold: {max_units}")
        print(f"  Total revenue: ${summary_by_product[top_name]['total']:,.0f}")
    else:
        print(f"There is a tie among {len(best_sellers)} products with {max_units} unit(s) sold:")
        for top_name in best_sellers:
            print(f"  - {top_name} (${summary_by_product[top_name]['total']:,.0f})")


# MAIN PROGRAM
def main():
    load_data()
    os.system("cls" if os.name == "nt" else "clear")
    choice = ""

    while choice != "11":
        show_menu()
        choice = input("Select an option: ").strip()

        if choice == "1":
            add_product()
        elif choice == "2":
            show_product_details()
        elif choice == "3":
            list_inventory()
        elif choice == "4":
            update_product()
        elif choice == "5":
            delete_product()
        elif choice == "6":
            record_sale()
        elif choice == "7":
            view_total_sales()
        elif choice == "8":
            view_sold_products()
        elif choice == "9":
            list_by_category()
        elif choice == "10":
            view_best_seller()
        elif choice == "11":
            print("\nClosing inventory system. See you soon.")
        else:
            print("\nInvalid option. Please select an option from 1 to 11.")


if __name__ == "__main__":
    main()

