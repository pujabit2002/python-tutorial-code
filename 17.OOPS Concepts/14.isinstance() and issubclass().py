#isinstance(obj,ClassName):-check if obj is an instance of ClassName or any SubClass.
class Animal:
    pass
class Dog(Animal):
    pass
d=Dog()
print(isinstance(d,Dog))        #True
print(isinstance(d,Animal))     #True
print(isinstance(d,int))        #False

#issubclass(ClassA, ClassB):- check if ClassA is a subclass of ClassB
print(issubclass(Dog,Animal))   #True
print(issubclass(Animal,Dog))   #False
print(issubclass(Dog,object))   #True