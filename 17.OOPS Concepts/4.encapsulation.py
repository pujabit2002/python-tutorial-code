#Simple oops method
class Bank:
    def __init__(self, name:str, balance:int)->None:
        self.name:str=name
        self.balance:int=balance    #agar hmm aise likhte hai(self.balance) tho hmm isko bahar bhi access kr sakate hai jaise ki aap dekh sakte hai print(b1.balance).
b1=Bank("Kumu",1000)
b1.balance=-1000
print(b1.balance)    #output:-> -1000

