class Animal:
    def speak(Self):
        print("Animal is speaking")

class Dog(Animal):
    def speak(self):
        #agar dono method(parent class aur child class ) same name hai tho agar hme parent class ke method ko bhi print karana hai tho super keyword use karte hai.super()speak()...
        #tho dono method ka output print ho jayega
        super().speak()
        print("Dog is barking")



d=Dog()
d.speak()