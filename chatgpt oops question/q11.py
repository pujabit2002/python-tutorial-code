"""
Product Inventory Management System
Python OOP – Intermediate Level
Create a class called Product.
1. Requirements
1. Create a class variable store_name = "Amazon Store".
2. Create a class variable total_products = 0.
3. Create a constructor (__init__) accepting:
   - product_name
   - product_id
   - price
4. Store these as instance variables.
5. Make price a private variable (__price).
6. Create a getter method get_price() to access the price.
7. Create a setter method set_price() to update the price.
8. Price must always be greater than zero.
9. Create an apply_discount() method to reduce the product price.
10. Create a display_details() method.
11. Increase total_products whenever a new product object is created.
2. Your task
Create these three product objects:
Product	Product ID	Price
Laptop	P101	₹60,000
Mobile	P102	₹30,000
Headphones	P103	₹5,000
Perform the following operations:
1. Apply a 10% discount on Laptop.
2. Apply a 20% discount on Mobile.
3. Update Headphones price to ₹4,000 using the setter.
4. Try updating Headphones price to ₹0.
5. Display all product details.
6. Display the total number of products.
3. Expected output
Store Name: Amazon Store

Product Name: Laptop
Product ID: P101
Price: 54000

Product Name: Mobile
Product ID: P102
Price: 24000

Product Name: Headphones
Product ID: P103
Price: 4000

Total Products: 3
"""

class Product:
    store_name="Amazon Store"
    total_products=0
    def __init__(self,product_name:str, product_id:str, price:int):
        self.product_name=product_name
        self.product_id=product_id
        self.__price=price
        Product.total_products+=1
    def get_price(self):
        return self.__price
    def set_price(self, new_price):
        if new_price<=0:
            print("invalid price")
        else :
            self.__price=new_price
    def apply_discount(self,discount):
        if discount<=0 or discount>=100:
            print("Invalid discount percentage")
        else:
            discount_amount=self.__price*discount/100
            self.__price=self.__price-discount_amount
    def display_details(self):
        print(f"Store Name: {Product.store_name}")
        print(f"Product name: {self.product_name}")
        print(f"Product ID: {self.product_id}")
        print(f"Price: {self.get_price():.2f}")

    @classmethod
    def display_total_Products(cls):
        print(f"Total Products: {cls.total_products}")
p1=Product("Laptop", "P101", 60000)
p2=Product("Mobile", "P102", 30000)
p3=Product("Headphones", "P103", 5000)
p1.apply_discount(10)
p2.apply_discount(20)
p3.set_price(4000)
p3.set_price(0)
p1.display_details()
p2.display_details()
p3.display_details()
Product.display_total_Products()
