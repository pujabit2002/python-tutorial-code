class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __str__(self)->str:
        return f"Point({self.x}, {self.y})"
p1=Point(3,4)
p2=Point(65,11)
print(p1)       #output:-Point(3, 4)
print(p2)       #output:-Point(65, 11)
