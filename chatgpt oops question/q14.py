"""
Vehicle and Car
Create a parent class Vehicle.

Requirements:
1. Store brand and model using __init__().
2. Create a method display_vehicle().
3. Create a child class Car.
4. Add an additional attribute fuel_type.
5. Use super() to initialize parent attributes.
6. Display all three attributes.
Expected output:
Brand: Toyota
Model: Fortuner
Fuel Type: Diesel
"""
class Vehicle:
    def __init__(self, brand, model):
        self.brand=brand
        self.model=model
    def display_vehicle(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
class Car(Vehicle):
    def __init__(self, brand, model, fuel_type):
        super().__init__(brand, model)
        self.fuel_type=fuel_type
    def display_fuel_type(self):
        self.display_vehicle()
        print(f"Fuel Type: {self.fuel_type}")
car=Car("Toyota", "Fortuner", "diesel")
car.display_fuel_type()