class Student:
    #Attributes
    roll_no=0
    name=""
    gender=""
    age=0
    #NOTE:-self:->class ke under jab hmm function banate hai tho bracket ke under self aate hai
    # ye method hai .... function nhi hai
    def display_details(self):            #self->self ka matlab jo objects call kr raha hai na wo iss self ke under aa jata hai
        print(f"Roll no = {self.roll_no}")
        print(f"Name = {self.name}")
        print(f"Gender = {self.gender}")
        print(f"Age = {self.age}")


#objects/Instance
student1=Student()
student2=Student()
student1.roll_no=1
student1.name="kupu"
student1.age=29
student1.gender="Male"
student1.display_details()
student2.display_details()