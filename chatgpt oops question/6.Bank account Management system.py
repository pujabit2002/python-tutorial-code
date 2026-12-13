"""Bank Account Management System
Intermediate Level
Topics: Encapsulation, Private Instance Variables, Getter Methods, Setter Methods, Data Validation, Class and Object.
Problem Statement
A bank wants to develop a Bank Account Management System using Python OOP.

Create a class named BankAccount.
Requirements
1. Create private instance variables inside the constructor:
- __account_holder
- __account_number
- __balance
2. Create getter methods:
- get_account_holder()
- get_account_number()
- get_balance()
These methods should return the corresponding private variable values.

3. Create a setter method:

set_balance(new_balance)

Validation rules:
- Balance cannot be negative.
- If the new balance is negative, print an error message.
- Otherwise, update the balance.
4. Create a method:

display_details()

Display all account details using getter methods.

5. Create a method:

deposit(amount)
- Amount must be greater than zero.
- Add the amount to the existing balance.
6. Create a method:

withdraw(amount)
- Amount must be greater than zero.
- Check whether sufficient balance is available.
- Deduct the amount from the balance.
7. Create an object and test all methods.

"""

class BankAccount:
    def __init__(self,account_holder:str, account_number:int, balance:int):
        self.__account_holder=account_holder
        self.__account_number=account_number
        self.__balance=0
        self.set_balance(balance)
    def get_account_holder(self):
        return self.__account_holder
    def get_account_number(self):
        return self.__account_number
    def get_balance(self):
        return self.__balance
    def set_balance(self, new_balance:int):
        if new_balance<0:
            print("Error: Balance cannot be negative")
        else:
            self.__balance=new_balance
    def display_details(self):
        print(f"Account Holder:{self.get_account_holder()}")
        print(f"Account Number: {self.get_account_number()}")
        print(f"Balance: {self.get_balance()}")
    def deposit(self,amount:int):
        if amount<=0:
            print("Error: Deposit amount must be greater than zero")
        else:
            self.set_balance(self.get_balance()+amount)
            print(f"Updated Balance: {self.get_balance()}")
    def withdraw(self,amount:float):
        if amount<=0:
            print("Error: Withdrawl amount must be greater than zero.")
        elif amount>self.get_balance():
            print("Error:Insufficient balance.")
        else:
            self.set_balance(self.get_balance() -amount)
            print(f"Updated Balance: {self.get_balance()}")
account1=BankAccount("Kumu", 12345,5000)
account1.display_details()
account1.deposit(2000)
account1.withdraw(1000)
account1.set_balance(-500)