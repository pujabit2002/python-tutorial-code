#Simple oops method
class Bank:
    def __init__(self, name:str, balance:int)->None:
        self.name:str=name
        self.balance:int=balance
b1=Bank("Kumu",1000)
b1.balance=-1000
print(b1.balance)    #output:-> -

