class Student:
    school="Kinesis international school"
    def __init__(self,name:str):
        self.name=name
s1=Student("Kumu")
s2=Student("Kupu")
print(s1.name)        #instance variable
print(s2.name)        #instance variable
print(s1.school)        #class variable
print(s2.school)        #class variable
print(Student.school)        #class variable
#1st way to change class variables
Student.school="xyz"
print(s1.school)        #class variable
print(s2.school)        #class variable
print(Student.school)        #class variable

s1.school="abc"     #maine sirf s1 instance mai change kiya hai. maine total class mai chnage nhi kita hai
print(s1.school)
print(s2.school)
print(Student.school)
