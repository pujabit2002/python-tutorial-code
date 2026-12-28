"""
Vehicle Rental Management System
Difficulty: Advanced
Problem statement
A vehicle rental company wants to manage different types of vehicles, such as cars and bikes.

Create a Python OOP program using inheritance and method overriding.
Requirements
1. Create a parent class Vehicle.
2. Add class variables:
   - company_name = "FastRide Rentals"
   - total_vehicles = 0
3. Create a constructor with:
   - vehicle_id
   - brand
   - rental_price (private variable)
4. Increment total_vehicles whenever a vehicle is created.
5. Create getter and setter methods for rental_price.
6. Create a method calculate_rent(days) that calculates the total rental cost.
7. Create a method display_details().
Create two child classes:
- Car
  - Additional variable: seating_capacity
  - Override calculate_rent() to apply a 10% discount when renting for more than 5 days.
  - Use super() to reuse parent functionality.
- Bike
  - Additional variable: engine_cc
  - Override display_details() and reuse the parent method using super().
8. Create two car objects and two bike objects.
9. Display their details and calculate rental costs.
10. Update one vehicle's rental price using the setter.
11. Print the total number of vehicles.
"""

class Vehicle:
    company_name = "FastRide Rentals"
    total_vehicles = 0

    def __init__(self, vehicle_id: str, brand: str, rental_price: float):
        self.vehicle_id = vehicle_id
        self.brand = brand
        self.__rental_price = rental_price

        Vehicle.total_vehicles += 1

    def get_rental_price(self):
        return self.__rental_price

    def set_rental_price(self, rental_price):
        if rental_price > 0:
            self.__rental_price = rental_price
        else:
            print("Invalid rental price!")

    # Calculate rent
    def calculate_rent(self, days):
        return self.__rental_price * days

    # Display details
    def display_details(self):
        print("\n----- Vehicle Details -----")
        print(f"Company: {Vehicle.company_name}")
        print(f"Vehicle ID: {self.vehicle_id}")
        print(f"Brand: {self.brand}")
        print(f"Rental Price: ₹{self.get_rental_price()} per day")


class Car(Vehicle):

    def __init__(self, vehicle_id, brand, rental_price, seating_capacity):
        super().__init__(vehicle_id, brand, rental_price)
        self.seating_capacity = seating_capacity

    def calculate_rent(self, days):
        total_rent = super().calculate_rent(days)

        if days > 5:
            total_rent = total_rent * 0.90

        return total_rent

    def display_details(self):
        super().display_details()
        print(f"Seating Capacity: {self.seating_capacity}")


class Bike(Vehicle):

    def __init__(self, vehicle_id, brand, rental_price, engine_cc):
        super().__init__(vehicle_id, brand, rental_price)
        self.engine_cc = engine_cc

    # Method overriding
    def display_details(self):
        super().display_details()
        print(f"Engine CC: {self.engine_cc}")

car1 = Car("C101", "Toyota", 3000, 5)
car2 = Car("C102", "Hyundai", 2500, 7)
bike1 = Bike("B101", "Royal Enfield", 1200, 350)
bike2 = Bike("B102", "Honda", 800, 160)


# Display details
car1.display_details()
car2.display_details()
bike1.display_details()
bike2.display_details()
print("\n----- Rental Costs -----")
print("Car 1 (7 days): ₹", car1.calculate_rent(7))
print("Car 2 (3 days): ₹", car2.calculate_rent(3))
print("Bike 1 (5 days): ₹", bike1.calculate_rent(5))
print("Bike 2 (10 days): ₹", bike2.calculate_rent(10))
car1.set_rental_price(3500)
print("\nUpdated Car 1 Rental Price:", car1.get_rental_price())
print("\nTotal Vehicles:", Vehicle.total_vehicles)