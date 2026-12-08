class Bank:
    def __init__(self, name:str, balance:int)->None:
        self.name:str=name
        #hmm balance ko private bana diye hai(__balance) ,krke tho balance ko set kaise ya add kaise kare ..  uske liye ek method banayege deposit krke
        self.__balance:int=balance
    def deposit(self,amount:int):
        if amount<0:
            print("Invalid amount")
        else:
            self.__balance=self.__balance+amount
            
    #agar hme balance ko print karna hoga tho ek get_balance name ka method banayege
    def get_balance(self):
        return self.__balance
b1=Bank("Kumu",10000)
print(b1.get_balance())
b1.deposit(500)
print(b1.get_balance())
b1.deposit(-10000)
print(b1.get_balance())


#Advance level
#print(b1.__Bank__balance)
#jab bhi koi hmm __balance banate hai na tho actually kya karta hai wo __Bank__balance internally kar deta hai.