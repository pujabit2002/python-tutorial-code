class Students:
    def set_details(self, roll_no:int, name:str, gender:str, age:int)->None:
        self.roll_no = roll_no
        self.name = name
        self.gender = gender
        self.age = age
    def display_details(self)->None:
        print(f"Roll no = {self.roll_no}")
        print(f"Name = {self.name}")
        print(f"Gender = {self.gender}")
        print(f"Age = {self.age}")
student1=Students()
student1.set_details(1,"Kumu", "male",28)
student1.display_details()