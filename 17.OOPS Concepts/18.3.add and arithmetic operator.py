class Distance:
    def __init__(self,km):
        self.km=km
    def __add__(self,other):
        return Distance(self.km+other.km)
d1=Distance(10)
d2=Distance(5)
print(d1+d2)        #output<__main__.Distance object at 0x000001F315425FA0>
new_distance=d1+d2
print(new_distance.km)      #output:-15


