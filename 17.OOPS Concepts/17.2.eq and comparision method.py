class Money:
    def __init__(self, amount):
        self.amount=amount
    def __eq__(self,other):
        return self.amount==other.amount
    def __lt__(self,other):
        return self.amount<other.amount
    def __le__(self,other):
        return self.amount<=other.amount
a=Money(100)
b=Money(100)
c=Money(80)
print(a==b)
print(a==c)
print(b==c)
print(a<b)
print(a>b)
print(a<=b)