"""
Shopping Cart Management System
Intermediate Level
Concepts: Nested dictionaries, shallow copy, deep copy, mutable objects.
Problem Statement
You are developing an e-commerce shopping cart system. A customer adds multiple products to their shopping cart.

The original shopping cart contains the following records:
Product ID	Product	Price	Quantity	Features
P101	Laptop	50000	1	16GB RAM, SSD
P102	Mobile	25000	2	5G, AMOLED
P103	Headphones	3000	1	Bluetooth, Noise Cancellation
Your tasks
Part 1: Create Original Records
1. Create a nested dictionary containing all three products.
2. Each product should have product name, price, quantity, and a features list.
Part 2: Shallow Copy
3. Create a shallow copy of the shopping cart.
4. Change the Laptop price to ₹55,000 in the copied cart.
5. Add Touchscreen to the Laptop features.
6. Change the Mobile quantity to 3.
7. Print the original and shallow-copied shopping carts.
Part 3: Deep Copy
8. Create a deep copy of the original shopping cart.
9. Change the Headphones price to ₹3,500 in the deep copy.
10. Add Wireless to the Headphones features.
11. Change the Laptop quantity to 2.
12. Print the original and deep-copied shopping carts.
Part 4: Understanding
13. Which modifications affected the original shopping cart?
14. Why did shallow copy share nested objects?
15. Why did deep copy keep the original records independent?
Important rules
- Use import copy.
- Use copy.copy() for shallow copy.
- Use copy.deepcopy() for deep copy.
- Don't use any solution from the internet.
- Try to write the complete code yourself.
Your turn: Send me your Python code. I'll evaluate it line by line, just like our previous exercise
"""
import copy
shopping_cart={
    "P101":{"Product":"Laptop", "Price":50000, "Quantity":1, "Features":["16GB RAM", "SSD"]},
    "P102":{"Product":"Mobile", "Price":25000, "Quantity":2, "Features":["5G", "AMOLED"]},
    "P103":{"Product":"Headphones", "Price":3000, "Quantity":1, "Features":["Bluetooth", "Noise Cancellation"]}
}
print("Original Shopping Cart:.")
print(shopping_cart)

shallow_cart=copy.copy(shopping_cart)
shallow_cart["P101"]["Price"]=55000
shallow_cart["P101"]["Features"].append("Touchscreen")
shallow_cart["P102"]["Quantity"]=3
print("\nOriginal Cart After Shallow Copy Modifications")
print(shopping_cart)
print("\nShallow Copied Cart:")
print(shallow_cart)

deep_cart=copy.deepcopy(shallow_cart)
deep_cart["P103"]["Price"] = 3500
deep_cart["P103"]["Features"].append("Wireless")
deep_cart["P101"]["quantity"] = 2

print("\nOriginal Cart After Deep Copy Modifications:")
print(shopping_cart)

print("\nDeep Copied Cart:")
print(deep_cart)