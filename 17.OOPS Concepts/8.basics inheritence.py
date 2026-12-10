class Animal:
    def __init__(self, name:str, age:int)->None:
        self.name=name
        self.age=age
    def speak(self):
        print(f"{self.name} is speaking")
    def sleep(self):
        print(f"{self.name} is sleeping")
class Dog(Animal):
    def bark(self):
        print(f"{self.name} is barking")
d1=Dog("Abc", 6)
d1.sleep()         #Abc is sleeping
d1.speak()         #Abc is speaking
d1.bark()          #Abc is barking
print(d1.age)      #6
print(d1.name)     #Abc