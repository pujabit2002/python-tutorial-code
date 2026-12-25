"""
Shopping Cart Management

An online shopping website has the following products:
Product	Price	Quantity
Laptop	₹55,000	1
Mobile	₹20,000	2
Mouse	₹500	3
Keyboard	₹1,200	1
Headphones	₹2,000	2
The website needs a shopping bill.
1. Display all product names.
2. Calculate the total quantity of products.
3. Calculate the total price of each product.
4. Calculate the complete shopping bill.
5. Find the most expensive product.
6. Find the cheapest product.
7. Apply a 10% discount if the total bill exceeds ₹50,000.
8. Display the final bill.
"""
products=[
    ["Laptop", 55000, 1],
    ["Mobile", 20000, 2],
    ["Mouse" , 500, 3],
    ["Keyboard", 1200, 1],
    ["Headphones", 2000, 2]
]
rows=len(products)
columns=len(products[0])
print(products)
for i in range(0,rows):
    for j in range(0,columns):
        