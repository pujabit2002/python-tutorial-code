class Flyer:
    def fly(Self):
        print("Flying...")
class Swimmer:
    def swim(self):
        print("Swimming")
class Duck(Flyer, Swimmer):
    def quack(self):
        print("quack!")
d=Duck()
d.fly()
d.swim()
d.quack()