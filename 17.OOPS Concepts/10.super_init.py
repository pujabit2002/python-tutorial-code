class Vehicle:
    def __init__(self,brand:str)->None:
        print("This is vehicle constructor")
class Car(Vehicle):
    def __init__(self, fuel:str)->None:
        print("This is car constructor")
car=Car("petrol")

#agar hmm vehicle class __init__ method ko use hai tho next programm