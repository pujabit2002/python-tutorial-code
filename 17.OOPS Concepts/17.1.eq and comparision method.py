class Money:
    def __init__(self,amount):
        self.amount=amount
    def __eq__(self,other):
        return self.amount == other.amount
    def __lt__(self,other):    #lt:- less then
        return self.amount < other.amount
a=Money(100)
b=Money(100)
c=Money(50)
print(a==b)
print(a==c)
print(a<c)
print(a>c)
#hmm 2 object ko compare kr rahe hai