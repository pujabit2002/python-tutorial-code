#Inheritence: Reusing Code Through Parent -Child Relationship
#Inhertence: Inheritence lets a new class (the child) automatically reuse the attributes and methods of an existing class (the parent).abs
#Real world analogy:- A Car IS A Vehicle - every car shares vehicle propertied (wheels,engline,fuel)
class Vehicle:
    def __init__(self,brand):
        self.brand=brand
    def start(self):
        print(f"{self.brand} starting up....")
class Car(Vehicle):              #hmm yaha par Vehicle class ko parameter mai diye hai tho jitna bhi parameter mai method hai wo sab yaha par aa gaya
    def drive(self):
        print(f"{self.brand} is driving!")
v=Vehicle("Maruti")
v.start()

"""NOTE:- hmm object jo v banaye usko vehicle class ka total method ko acces kr sakte hai.....but
Car class ke method ko hmm accesee nhi ke sakte hai kyuki hmm jo object banaye hai wo Vehicle class ke liye hai   v=Vehicle("Maruti")..... but
hme dono class(Vehicle, Car) ko method ko access karna hai tho hmm uska last bala class access karege v=C("Maruti")   aise likhege
"""
  