"""
Q81: Product Price Lookup (HW)
Construct a dictionary containing four product names and their
prices. Prompt the user to enter a product name. Use the in
keyword to check if it exists; if so, display its price. Otherwise,
inform the user "Product not found."
"""
product_name={"kurkure":50, "chocolate":100, "chips": 60, "biscuits": 80}
user_product_name=input("Enter the prooduct name: ")
if user_product_name in product_name:
    print(product_name[user_product_name])
else:
    print("Product not found")