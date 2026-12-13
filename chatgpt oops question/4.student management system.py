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