class Student:
    school="Kinesis international School"
    def __init__(self,name:str)-> None:
        self.name=name
s1=Student("Kumu")
s2=Student("Puja")
print(s1.name)
print(s2.name)
print(s1.school)
print(s2.school)
print(Student.school)