"""
Student Management System
Beginner Level
Topics: Class, Object, self, Instance Variables, Methods.

Problem Statement:

Create a class called Student to store and display student information.

Requirements:
1. Create a class named Student.
2. Define an __init__() constructor.
3. Create the following instance variables:
   - student_name
   - roll_number
   - course
4. Create a method called display_details() to display all student information.
5. Create a method called introduce() that prints a student's introduction.
6. Create three different objects of the Student class.

"""
class Student:
    def __init__(self,student_name:str, roll_number:int,course:str):
        self.student_name=student_name
        self.roll_number=roll_number
        self.course=course
    def display_details(self):
        print(f"Student Name: {self.student_name}")
        print(f"Roll Number: {self.roll_number}")
        print(f"Course: {self.course}")
    def introduce(self):
        print(f"Hello, my name is {self.student_name}")
        print(f"I am studying {self.course}.")
s1=Student("Kumu", 101, "AI and Data Science")
s1.display_details()
s1.introduce()