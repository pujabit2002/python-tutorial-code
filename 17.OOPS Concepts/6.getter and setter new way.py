class Student:
    def __init__(self,name)->None:
        self.__name=name
    @property
    def name(self):
        print("calling")
        return self.__name
s1=Student("Kumod")
print(s1.name)   #agar @property use karte hai tho print(s1.name()) iske jagah par print(s1.name) lihege