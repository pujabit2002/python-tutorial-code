class BankAccount:
    def __init__(self,account_holder:str, account_number:int, balance:int):
        self.account_holder=account_holder
        self.account_number=account_number
        self.balance=balance
    def display_details(self):
        print(f"Account holder = {self.account_holder}")
        print(f"Account_number = {self.account_number}")
        print(f"balance = {self.balance}")
    def deposit(self, amount:int):
        if amount>0:
            self.balance=self.balance+amount
            print(f"{amount} deposited successfully")
        else:
            print("Invalid deposit amount")
            
    def withdraw (self, amount:int):
        if amount<=0:
            print("Invalid withdrawl amount")
        elif amount>self.balance:
            print("Insufficient balance")
        else:
            self.balance=self.balance-amount
            print(f"{amount} withdrawn successfully")
    def check_balance(self):
        print(f"current balance: {self.balance}")
    def transfer_money(self,other_account,amount:int):
        if amount<=0:
            print("Invalid transfer amount")
        elif amount>self.balance:
            print("Insufficient balance for transfer") 
        else:
            self.balance=self.balance-amount
            other_account.balance=other_account.balance+amount
            print(f"{amount} transeferred successfully.")
account=BankAccount("Puja",101,10000)
account1=BankAccount("Kumu",102,5000)
account.display_details()
account.deposit(2000)
account.withdraw(1000)
account.transfer_money(account1,3000)   
print("puja account")
account.check_balance()
print("Rahul account")
account1.check_balance()