class Student:
    #Attributes
    roll_no=0
    name=""
    gender=""
    age=0

#object/Instance
student1=Student()
student2=Student()
student1.roll_no=1
student1.name="Kupu"
student1.gender="Male"
student1.age=88
print(student1)        #output:-<__main__.Student object at 0x0000029ABEA85F40>
print(student1.roll_no)       #output:- 1 
print(student1.name)           #output:-Kupu
print(student1.gender)          #output:-Male
print(student1.age)             #output:-88
print("----------------")

student2.roll_no=2
student2.name="kumu"
student2.age=29
student2.gender="Male"
print(student2)                 #output:-<__main__.Student object at 0x000001E89B4165D0>
print(student2.roll_no)         #output:-2
print(student2.name)            #output:-kumu
print(student2.age)             #output:-29
print(student2.gender)          #output:-Male