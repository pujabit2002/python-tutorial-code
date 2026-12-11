class Distance:
    def __init__(self,km):
        self.km=km
    def __add__(self,other):
        return self.km+other.km
d1=Distance(10)
d2=Distance(5)
print(d1+d2)
