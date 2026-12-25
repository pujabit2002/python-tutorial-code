#question 1:  Stuednt Managemnet System
"""
Student Management System
Create a class called Student.

Requirements:
1. Create a class variable school_name = "ABC School".
2. Create a class variable total_students = 0.
3. Create an __init__() constructor that accepts:
   - name
   - roll_number
   - marks
4. Store these as instance variables.
5. Increase total_students by 1 whenever a new object is created.
6. Create a method display_details() to display student information.
7. Create a method to display the total number of students.
"""
class Student:
    school_name="ABC School"
    total_students=0
    def __init__(self, name:str, roll_number:int, marks:int):
        self.name=name
        self.roll_number=roll_number
        self.marks=marks
        Student.total_students=Student.total_students+1
    def display_details(self):
        print(f"School Name: {Student.school_name}")
        print(f"Student Name: {self.name}")
        print(f"Roll Number: {self.roll_number}")
        print(f"Marks:{self.marks}")
        print()
    @classmethod
    def display_total_students(cls):
        print(f"Total Students: {cls.total_students}")
s1=Student("Kumu",20, 98)
s2=Student("Kupu", 15,89)
s1.display_details()
s2.display_details()
Student.display_total_students()