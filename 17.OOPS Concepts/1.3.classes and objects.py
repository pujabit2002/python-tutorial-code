# hme object karne ke baad jo variable jaise ki (name,gender,age,roll_no) banate the na usko na banana par iske liye 
class Student:
    #Attributes
    roll_no=0
    name=""
    gender=""
    age=0
    #Methods
    def set_details(self):
        self.roll_no=int(input("Enter roll number = "))
        self.name=input("Enter name = ")
        self.gender=input("Enter gender = ")
        self.age=int(input("Enter age = "))
    #Methods
    def display_details(self):
        print(f"Roll no = {self.roll_no}")
        print(f"Name = {self.name}")
        print(f"Gender = {self.gender}")
        print(f"Age = {self.age}")


#objects/Instances
student1=Student()
student1.set_details()
student1.display_details()
print("-----------------")
student2=Student()
student2.set_details()
student2.display_details()