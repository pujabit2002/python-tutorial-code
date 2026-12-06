class Student:
    #Attributes
    roll_no=0
    name=""
    gender=""
    age=0
    #Methods
    def set_details(self,roll_no:int, name:str, gender:str, age:int)->None:
        self.roll_no=roll_no
        self.name=name
        self.gender=gender
        self.age=age
    #Methods
    def display_details(self) -> None:
        print(f"Roll no = {self.roll_no}")
        print(f"Name = {self.name}")
        print(f"Gender = {self.gender}")
        print(f"Age = {self.age}")
#objects/Instance
student1=Student()
student1.set_details(1, "Kumu", "Male", 29)
student1.display_details()