# Bakery Inventory and Sales Management System
# Name: Mekh Gurung
# Student ID: 1037135
# Date: 22/06/26

# Bakery Inventory and Sales Management System
# Name: Mekh Gurung
# Student ID: 1037135
# Date: 22/06/26

product_name = ""
product_price = 0.0
product_stock = 0
product_sold = 0


def display_menu():
    print("\n==============================")
    print(" Bakery Inventory System")
    print("==============================")
    print("1. View Product")
    print("2. Add Product")
    print("3. Sell Product")
    print("4. Restock Product")
    print("5. Search Product")
    print("6. Low Stock Report")
    print("7. Total Revenue")
    print("8. Exit")

def display_product_details():
    print("Product Name :", product_name)
    print("Price        : $", product_price)
    print("Stock        :", product_stock)
    print("Units Sold   :", product_sold)

def view_product():
    print("\n===== Product Information =====")

    if product_name == "":
        print("No product has been added yet.")
    else:
        display_product_details()

def add_product():
    global product_name, product_price, product_stock, product_sold

    print("\n===== Add Product =====")

    product_name = input("Enter product name: ")
    product_price = float(input("Enter product price: $"))
    product_stock = int(input("Enter stock quantity: "))
    product_sold = 0

    print("\nProduct added successfully!")


def sell_product():
    global product_stock, product_sold

    print("\n===== Sell Product =====")

    if product_name == "":
        print("No product has been added yet.")

    else:
        print("Product:", product_name)
        print("Current Stock:", product_stock)

        quantity = int(input("Enter quantity sold: "))

        if quantity <= 0:
            print("Quantity must be greater than 0.")

        elif quantity > product_stock:
            print("Not enough stock available.")

        else:
            product_stock = product_stock - quantity
            product_sold = product_sold + quantity

            print("Sale successful!")
            print("Remaining Stock:", product_stock)


def restock_product():
    global product_stock

    print("\n===== Restock Product =====")

    if product_name == "":
        print("No product has been added yet.")
    else:
        print("Product:", product_name)
        print("Current Stock:", product_stock)

        quantity = int(input("Enter restock quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than 0.")
        else:
            product_stock = product_stock + quantity
            print("Restock successful!")
            print("Updated Stock:", product_stock)


def search_product():
    print("\n===== Search Product =====")

    if product_name == "":
        print("No product has been added yet.")

    else:
        search_name = input("Enter product name to search: ")

        if search_name.lower() == product_name.lower():
            print("Product Found!")
            display_product_details()

        else:
            print("Product not found.")


def low_stock_report():
    print("\n===== Low Stock Report =====")

    if product_name == "":
        print("No product has been added yet.")

    elif product_stock < 5:
        print("WARNING!")
        print(product_name, "is running low on stock.")
        print("Current Stock:", product_stock)

    else:
        print(product_name, "has sufficient stock.")
        print("Current Stock:", product_stock)


def total_revenue():
    print("\n===== Total Revenue =====")

    if product_name == "":
        print("No product has been added yet.")

    else:
        revenue = product_price * product_sold

        print("Product Name:", product_name)
        print("Price: $", product_price)
        print("Units Sold:", product_sold)
        print("Total Revenue: $", revenue)

print("Welcome to Bakery Inventory Management System")

while True:
    display_menu()

    choice = input("\nChoose an option: ").strip()

    if choice == "1":
        view_product()

    elif choice == "2":
        add_product()

    elif choice == "3":
        sell_product()

    elif choice == "4":
        restock_product()

    elif choice == "5":
        search_product()

    elif choice == "6":
        low_stock_report()

    elif choice == "7":
        total_revenue()

    elif choice == "8":
        print("\nThank you for using Bakery Inventory System.")
        break

    else:
        print("\nInvalid option. Please choose 1 to 8.")