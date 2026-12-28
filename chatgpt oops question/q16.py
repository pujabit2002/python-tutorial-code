"""
Student Management System
Create a Student class with these requirements:
1. Each student should have name, roll_number, and marks.
2. Create a class variable school_name = "ABC School".
3. Create a class variable total_students = 0.
4. Use __init__() to initialize student information.
5. Make marks a private variable.
6. Create a getter method to access marks.
7. Create a setter method to update marks. Marks must be between 0 and 100.
8. Create a display_details() method to display student information.
9. Create three student objects and print the total number of students.
Your task: Write the complete Python code yourself.
"""
class Student:
    school_name="ABC School"
    total_students=0
    def __init__(self, name:str, roll_number:int, marks:int):
        self.name=name
        self.roll_number=roll_number
        self.__marks=marks
        Student.total_students+=1
    def get_marks(self):
        return self.__marks
    def set_marks(self, marks):
        if 0<=marks<=marks:
            self.__marks=marks
        else:
            print("Invalid marks! Enter marks between 0 and 100")
    def display_details(self):
        print(f"Student Name: {self.name}")
        print(f"Roll number: {self.roll_number}")
        print(f"School Name: {self.school_name}")
        print(f"Marks: {self.get_marks()}")
student1=Student("Puja", 101, 85)
student2=Student("Rahul", 102, 90)
student3=Student("Amit", 103, 78)
student1.display_details()
student2.display_details()
student3.display_details()
student1.set_marks(95)
print(f"Updated Marks: {student1.get_marks()}")
print(f"Total Students: {Student.total_students}")
