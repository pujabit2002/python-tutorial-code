#jab hmm objects banate hai tho objects ke under hi value bhejna hai tho hmm __init__ method use karte hai.
class Students:
    def __init__(self,roll_no:int, name:str, gender:str, age:int)->None:
        print("constructor")
        self.roll_no=roll_no
        self.name=name
        self.gender=gender
        self.age=age
    #Methods
    def display_details(self)->None:
        print(f"Roll no = {self.roll_no}")
        print(f"Name = {self.name}")
        print(f"Gender = {self.gender}")
        print(f"Age = {self.age}")
#objects/Instance
student1=Students(1,"Kumu","Male", 29)
student1.display_details()


