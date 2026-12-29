"""
Shopping Cart Management System
Intermediate Level
Problem: Create a Python program that manages an online shopping cart.
Requirements
1. Create a dictionary containing product names and prices.
2. Display all available products.
3. Allow users to add products to their shopping cart.
4. Store selected products in a list.
5. Allow users to remove products from the cart.
6. Calculate the total shopping amount.
7. Apply a 10% discount if the total exceeds ₹5,000.
8. Use a set to store unique product categories.
9. Create separate functions for displaying products, adding products, removing products, and calculating the bill.
10. Handle invalid product names and invalid inputs using exception handling.
"""

products = {
    "Laptop": 45000,
    "Mouse": 500,
    "Keyboard": 1500,
    "Monitor": 12000,
    "Headphones": 2000
}

categories = {
    "Laptop": "Electronics",
    "Mouse": "Accessories",
    "Keyboard": "Accessories",
    "Monitor": "Electronics",
    "Headphones": "Accessories"
}

cart = []


def display_products():
    print("\n----- Available Products -----")

    for name, price in products.items():
        print(f"{name}: Rs. {price}")


def add_product(product_name):
    if product_name in products:
        cart.append(product_name)
        print(f"{product_name} added to cart!")
    else:
        print("Product not available!")


def remove_product(product_name):
    if product_name in cart:
        cart.remove(product_name)
        print(f"{product_name} removed from cart!")
    else:
        print("Product not found in cart!")


def calculate_bill():
    total = 0

    for product in cart:
        total += products[product]

    discount = 0

    if total > 5000:
        discount = total * 0.10

    final_amount = total - discount

    print("\n----- Shopping Bill -----")

    for product in cart:
        print(f"{product}: Rs. {products[product]}")

    print(f"\nTotal Amount: Rs. {total}")
    print(f"Discount: Rs. {discount}")
    print(f"Final Amount: Rs. {final_amount}")


def display_categories():
    unique_categories = set(categories.values())

    print("\n----- Product Categories -----")

    for category in unique_categories:
        print(category)


try:
    while True:

        print("\n1. Display Products")
        print("2. Add Product")
        print("3. Remove Product")
        print("4. Display Cart")
        print("5. Calculate Bill")
        print("6. Display Categories")
        print("7. Exit")

        choice = int(input("\nEnter your choice: "))

        if choice == 1:
            display_products()

        elif choice == 2:
            product_name = input("Enter product name: ").title()
            add_product(product_name)

        elif choice == 3:
            product_name = input("Enter product name: ").title()
            remove_product(product_name)

        elif choice == 4:
            print("\nYour Cart:", cart)

        elif choice == 5:
            calculate_bill()

        elif choice == 6:
            display_categories()

        elif choice == 7:
            print("Thank you for shopping!")
            break

        else:
            print("Invalid choice! Try again.")

except ValueError:
    print("Invalid input! Please enter a number.")

