"""
Create a class called BankAccount.
Requirements
1. Create a class variable bank_name = "SBI".
2. Create an instance variable account_holder.
3. Create a private instance variable __balance.
4. Create a constructor (__init__) accepting account_holder and balance.
5. Create a getter method get_balance() to access the balance.
6. Create a setter method set_balance() to update the balance.
7. Balance must never be negative.
8. Create a deposit() method to add money.
9. Create a withdraw() method to withdraw money.
"""
class BankAccount:
    bank_name="SBI"
    def __init__(self, account_holder:str, balance:float):
        self.account_holder=account_holder
        self.__balance=balance
    def get_balance(self):
        return self.__balance
    def set_balance(self, new_balance):
        if new_balance<=0:
            print("Invalid new balance")
        else:
             self.__balance=new_balance
    def deposit(self, money):
        if money<=0:
            print("Invalid Money")
        else:
            self.__balance=self.__balance+money
    def withdraw(self, money):
        if money <=0:
            print("Invalid withdrawl money")
        elif money>self.__balance:
            print("Withdrawl failed, Insufficient balance")
        else:
            self.__balance=self.__balance-money
    def display_details(self):
        print(f"Bank Name = {BankAccount.bank_name}")
        print(f"Account holder: {self.account_holder}")
        print(f"Final Balance: {self.get_balance()}")
acc1=BankAccount("kupu",10000)
acc1.deposit(2000)
acc1.withdraw(3000)
acc1.display_details()