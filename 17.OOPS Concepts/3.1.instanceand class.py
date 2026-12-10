class Student:
    school="Kinesis international School"
    def __init__(self,name:str)-> None:
        self.name=name
s1=Student("Kumu")
s2=Student("Puja")
print(s1.name)    #instance variable
print(s2.name)     #instance variable
print(s1.school)    #classs variables
print(s2.school)    #class variables
print(Student.school)   #class variables
