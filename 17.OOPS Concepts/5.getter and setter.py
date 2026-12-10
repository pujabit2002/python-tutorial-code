class Student:
    def __init__(self,name)->None:
        self.__name=name
    #Getter
    def get_name(self):
        return self.__name
    #setter
    def set_name(self,new_name:str):
        self.__name=new_name
s1=Student("Kumod")
print(s1.get_name())        #output:-Kumod
s1.set_name("xyz")
print(s1.get_name())        #output:-xyz