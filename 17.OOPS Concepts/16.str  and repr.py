class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __str__(self) -> str:
        return "hello"
p1=Point(3,4)
print(p1)   #def __str__ likhne se jo hmm likhte the ki print(pl.display_details) wo nhi likhna par raha hai. aur hmm kuch bhi return kara sakte hai