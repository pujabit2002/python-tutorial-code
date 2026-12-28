"""
Online Shopping & Order Management System
Difficulty: Advanced
Problem statement
An e-commerce company wants to develop an order management system using Python OOP.

Create a program that manages different types of orders: regular orders and premium orders.
Requirements
1. Create a parent class Order:
- Class variable: store_name = "Amazon Store"
- Class variable: total_orders = 0
- Constructor should initialize:
  - order_id
  - customer_name
  - price (private variable)
- Increment total_orders whenever an order is created.
- Create getter and setter methods for price.
- Create a calculate_total() method.
- Create a display_details() method.
2. Create a child class PremiumOrder:
- Inherit from Order.
- Add an instance variable membership_type.
- Use super().__init__() to initialize parent attributes.
- Override calculate_total():
  - Give a 15% discount if the order price is above ₹5,000.
  - Otherwise, apply no discount.
- Override display_details().
- Use super() to reuse the parent method.
3. Create another child class ExpressOrder:
- Inherit from Order.
- Add an instance variable delivery_charge.
- Override calculate_total() to add the delivery charge.
- Use super() to calculate the original order amount.
4. Create objects:
- Two regular orders.
- Two premium orders.
- Two express orders.
5. Test these operations:
- Display all order details.
- Calculate the final amount for every order.
- Update one order's price using the setter.
- Display the total number of orders.
"""
class Order:
    store_name = "Amazon Store"
    total_orders = 0

    def __init__(self, order_id: str, customer_name: str, price: float):
        self.order_id = order_id
        self.customer_name = customer_name
        self.__price = price

        Order.total_orders += 1

    # Getter
    def get_price(self):
        return self.__price

    # Setter
    def set_price(self, price):
        if price > 0:
            self.__price = price
        else:
            print("Invalid price!")

    # Calculate total
    def calculate_total(self):
        return self.__price

    # Display details
    def display_details(self):
        print("\n----- Order Details -----")
        print(f"Store: {Order.store_name}")
        print(f"Order ID: {self.order_id}")
        print(f"Customer: {self.customer_name}")
        print(f"Price: ₹{self.get_price()}")
        print(f"Final Amount: ₹{self.calculate_total()}")


# Child class 1
class PremiumOrder(Order):

    def __init__(self, order_id, customer_name, price, membership_type):
        super().__init__(order_id, customer_name, price)
        self.membership_type = membership_type

    # Method overriding
    def calculate_total(self):
        total = super().calculate_total()

        if total > 5000:
            total = total * 0.85

        return total

    def display_details(self):
        print("\n----- Premium Order -----")
        super().display_details()
        print(f"Membership: {self.membership_type}")


# Child class 2
class ExpressOrder(Order):

    def __init__(self, order_id, customer_name, price, delivery_charge):
        super().__init__(order_id, customer_name, price)
        self.delivery_charge = delivery_charge

    # Method overriding
    def calculate_total(self):
        total = super().calculate_total()
        return total + self.delivery_charge

    def display_details(self):
        print("\n----- Express Order -----")
        super().display_details()
        print(f"Delivery Charge: ₹{self.delivery_charge}")


# Creating regular order objects
order1 = Order("O101", "Puja", 3000)
order2 = Order("O102", "Rahul", 4500)

# Creating premium order objects
order3 = PremiumOrder("O103", "Amit", 8000, "Gold")
order4 = PremiumOrder("O104", "Priya", 4000, "Silver")

# Creating express order objects
order5 = ExpressOrder("O105", "Neha", 2500, 200)
order6 = ExpressOrder("O106", "Rohan", 6000, 300)


# Display all order details
orders = [order1, order2, order3, order4, order5, order6]

for order in orders:
    order.display_details()


# Update order price
order1.set_price(5000)

print("\nUpdated Order Price:", order1.get_price())
print("Updated Total:", order1.calculate_total())


# Total orders
print("\nTotal Orders:", Order.total_orders)
