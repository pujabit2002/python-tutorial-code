"""
Student Management System
Beginner · Class & Object
Real-world scenario:

You are developing a Student Management System for a college.

The college wants to store student information and calculate each student's academic performance.

Every student has the following information:
- Student name
- Roll number
- Python marks
- Mathematics marks
- English marks
Your tasks:
1. Create a class named Student.
2. Create a constructor (__init__) that accepts all five details.
3. Store these details using self.
4. Create a method named display_details() to display student information.
5. Create a method named calculate_total() to calculate the total marks.
6. Create a method named calculate_percentage() to calculate the percentage. Assume each subject has a maximum of 100 marks.
7. Create at least two student objects.
8. Call all methods using the objects

"""



class Student:
    def __init__(self,student_name:str,roll_no:int,python_marks:int,mathematices_marks:int,english_marks:int):
        self.student_name=student_name
        self.roll_no=roll_no
        self.python_marks=python_marks
        self.mathematices_marks=mathematices_marks
        self.english_marks=english_marks
    def display_details(self):
        print(f"Student Name = {self.student_name}")
        print(f"Roll no = {self.roll_no}")
        print(f"Pyhton Marks = {self.python_marks}")
        print(f"Mathematics Marks = {self.mathematices_marks}")
        print(f"English Marks = {self.english_marks}")
    def calculate_total(self):
        return sum([self.python_marks,self.mathematices_marks,self.english_marks])
    def percentage(self):
        total=self.calculate_total()
        percentage=(total/300)*100
        return percentage
s1=Student("kumu", 1, 10,20,30)
s1.display_details()
total=s1.calculate_total()
print(total)
percent=s1.percentage()
print(percent)





