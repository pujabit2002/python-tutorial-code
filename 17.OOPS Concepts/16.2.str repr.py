class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __str__(self)->str:
        return f"Point({self.x}, {self.y})"
    def __repr__(self):
        return f"Point(x={self.x},y={self.y})"

"""
__str__ and __repr__ dono mai difference kya hai :- 
Agar normal print karana hai tho print(p1) or print(p2) likho __str__ likho
Agar koi aisa developer hai koi ek aisa banda hai ki jiske uske baare mai aur deep janana hia ya aur details chahiye tab aap __repr__ use karo jo developer hoga na bss wo print(repr(p1)) likega ki aur uska details jaan saku
ek normal banda hoga __repr__kabhi use nhi karega but ye dusre developer ke liye hai jo thora aur details de de hme
"""
p1=Point(3,4)
p2=Point(65,11)
print(p1)           #output:-Point(3, 4)
print(p2)           #output:-Point(65, 11)
print(repr(p1))     #output:-Point(x=3,y=4)
print(repr(p2))     #output:-Point(x=65,y=11)