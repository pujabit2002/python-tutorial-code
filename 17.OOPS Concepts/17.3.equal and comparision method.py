class Money:
    def __init__(self, amount):
        self.amount=amount
    def __eq__(self,other):
        return self.amount==other.amount
    def __lt__(self,other):
        return self.amount<other.amount
    def __le__(self,other):       #__le__ means less tha equal to 
        return self.amount<=other.amount
    def __gt__(self,other):
        return self.amount>other.amount
    def __gt__(self,other):
        return self.amount>=other.amount
    
a=Money(100)
b=Money(100)
c=Money(80)
print(a==b)         #output:-True
print(a==c)         #output:-False
print(b==c)         #output:-False
print(a<b)         #output:-False
print(a>b)         #output:-False
print(a<=b)         #output:-True
print(a>c)          #output:-True
print(a>=b)         #output:-True
#hmm 2 object ko compare kr rahe hai.