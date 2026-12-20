"""
Shopping Cart Management System
Medium Level
Scenario:

You are developing a shopping cart management system for an e-commerce application.

A customer has added the following products to their shopping cart:

["Laptop", "Mobile", "Headphones", "Keyboard", "Mouse", "Monitor"]

Your task is to manage the shopping cart using Python lists.
Tasks
1. Create a list containing 6 products.
2. Find the total number of products using a built-in function.
3. Display the first and last products using indexing.
4. Update the second product to "iPhone".
5. Extract the first three products using slicing.
6. Iterate through the list using a while loop.
7. Iterate through the list using a for loop.
8. Use enumerate() to display product numbers and names, starting from 1.
9. Add "Tablet" using append().
10. Insert "Smartwatch" at the second position using insert().
11. Remove the last product using pop().
12. Remove "Keyboard" using remove().
13. Sort products alphabetically using sort().
14. Create a new reverse-alphabetically sorted list using sorted().
15. Reverse the original list using reverse().
16. Find the index of "Mobile" using index().
17. Count how many times "Mouse" appears using count().
18. Check whether "Laptop" exists using the membership operator.
19. Use list comprehension to create a new list containing products whose names have more than 5 characters.
"""

products=["Laptop", "Mobile", "Headphones", "Keyboard", "Mouse", "Monitor"] 
#Total number pf products
print(f"Total number of products: {len(products)}")

#Display the first element
print(f"Display the first element: {products[0]}")

#Display the last element
print(f"Display the last element: {products[-1]}")

#update the 2nd product
products[1]="Iphone"
print(f"update the 2nd product: {products}")

#first three products using slicing
print(f"first three products using slicing {products[0:3]}")

#6. list using while loop
i=0
while(i<len(products)):
    print(products[i], end=" ")
    i=i+1
print()

#list using for loop
for i in products:
    print(i,end=" ")
print()

#enumerate 
for product_number, names in enumerate(products, start=1):
    print(f"Product numbers ={product_number} , Names: {names}")


#Add "Tablet" using append()
products=["Laptop", "Mobile", "Headphones", "Keyboard", "Mouse", "Monitor"] 
products.append("Tablet")
print(products)
  

#Insert "Smartwatch" at the second position using insert().
products.insert(1,"smartwatch")
print(products)

#Remove the last product using pop().
x=products.pop()
print(x)

#Remove "Keyboard" using remove().
products.remove("Keyboard")
print(products)

#Sort products alphabetically using sort().
products.sort()
print(products)

#Create a new reverse-alphabetically sorted list using sorted().
new_reverse_list=sorted(products,reverse=True)
print(new_reverse_list)

#Reverse the original list using reverse().
products.reverse()
print(products)

#Find the index of "Mobile" using index().
print(products.index("Mobile"))

#Count how many times "Mouse" appears using count().
print(products.count("Mouse"))

#Check whether "Laptop" exists using the membership operator.
x="Laptop"
if x in products:
    print("Yes , Laptop is exits")
else:
    print("Not exits")


#Use list comprehension to create a new list containing products whose names have more than 5 characters.
new_list=[i for i in products if len(i) >5 ]
print(new_list)