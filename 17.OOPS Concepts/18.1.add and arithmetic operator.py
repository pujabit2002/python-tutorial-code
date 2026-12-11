class Distance:
    def __init__(self,km):
        self.km=km
    def __add__(self,other):        #hmm __add__method isliye use ki direct 2 object ko add kr sake
        return self.km+other.km
d1=Distance(10)
d2=Distance(5)
print(d1+d2)
