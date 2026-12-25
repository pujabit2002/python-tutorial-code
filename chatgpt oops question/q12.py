"""
Animal and Dog
Beginner – Basic Inheritance
Create a parent class Animal and a child class Dog.

Requirements:
1. Create a parent class named Animal.
2. Define a method eat() that prints "Animal is eating".
3. Create a child class named Dog that inherits from Animal.
4. Define a method bark() that prints "Dog is barking".
5. Create an object of the Dog class.
6. Call both eat() and bark() using the Dog object.
Expected output:
Animal is eating
Dog is barking
"""
class Animal:
   def eat(self):
      print("Animal is eating")
class Dog(Animal):
   def bark(self):
      print("Dog is barking")
dog=Dog()
dog.eat()
dog.bark()