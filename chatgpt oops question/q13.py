"""
Person and Student
Create a parent class Person.

Requirements:
1. Create an __init__() constructor.
2. Store name and age.
3. Create a method display_person().
4. Create a child class Student.
5. Add course as an additional attribute.
6. Display all three attributes using a Student object.
Expected output:
Name: Puja
Age: 24
Course: M.Tech AI
"""
class Person:
    def __init__(self, name:str, age:int):
        self.name=name
        self.age=age
    def display_person(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name,age)
        self.course=course
    def display_student(self):
        self.display_person()
        print(f"COurse: {self.course}")
student=Student("Puja", 24,"M>Tech AI")
student.display_student()