"""
Bank Account Management System
Beginner–Intermediate
 Class + Object + Constructor + Methods


Real-world problem:

Imagine you are developing a banking application like SBI YONO.

The bank wants a system where customers can create accounts, deposit money, withdraw money, transfer money, and check their account balance.

You need to implement this system using Python OOP.
Your task
Create a class named BankAccount.

1. Constructor (__init__)

Initialize these attributes:
- account_holder
- account_number
- balance
2. Create the following methods:

Method 1: display_account_details()
- Display account holder name.
- Display account number.
- Display current balance.
Method 2: deposit(amount)
- Add money to the existing balance.
- Deposit amount must be greater than zero.
- Display the updated balance.
Method 3: withdraw(amount)
- Withdraw money from the account.
- Amount must be greater than zero.
- Customer cannot withdraw more than the available balance.
- Display an appropriate message.
Method 4: check_balance()

- Display the current account balance.

Method 5: transfer_money(other_account, amount)
- Transfer money from one account to another.
- Deduct money from the sender's account.
- Add money to the receiver's account.
- Check whether sufficient balance is available.
- Do not allow zero or negative transfers.
Test your class
Create two objects:

Perform these operations:
1. Display both account details.
2. Deposit ₹2,000 into Puja's account.
3. Withdraw ₹1,000 from Puja's account.
4. Transfer ₹3,000 from Puja's account to Rahul's account.
5. Display the final balance of both accounts.

"""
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