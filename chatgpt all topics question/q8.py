"""
OOP-Based Bank Account Management System
Topics covered:
- Classes and objects
- Constructor (__init__)
- Instance variables and class variables
- Encapsulation
- Private attributes
- Getter and setter methods
- Inheritance
- Method overriding
- super() and super().__init__()
- Polymorphism
- Exception handling
Problem Statement
Create a Bank Account Management System using Python OOP.

Your program should support:
1. Create a bank account.
2. Deposit money.
3. Withdraw money.
4. Check account balance.
5. Display account details.
6. Create a savings account with a minimum balance.
7. Override the withdrawal method in the savings account.
8. Track the total number of bank accounts.
"""

class BankAccount:

    bank_name = "SBI Bank"
    total_accounts = 0

    def __init__(self, account_holder, account_number, balance):

        self.account_holder = account_holder
        self.account_number = account_number
        self.__balance = balance

        BankAccount.total_accounts += 1

    # Getter method
    def get_balance(self):
        return self.__balance

    # Setter method
    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Invalid balance!")

    # Deposit money
    def deposit(self, amount):

        if amount > 0:
            self.__balance += amount
            print("Deposit successful!")
        else:
            print("Invalid deposit amount!")

    # Withdraw money
    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid withdrawal amount!")

        elif amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful!")

        else:
            print("Insufficient balance!")

    # Display account details
    def display_details(self):

        print("\nAccount Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        print("Bank Name:", BankAccount.bank_name)
        print("Balance:", self.__balance)


# Child class
class SavingsAccount(BankAccount):

    minimum_balance = 1000

    def __init__(self, account_holder, account_number, balance):

        super().__init__(
            account_holder,
            account_number,
            balance
        )

    # Method overriding
    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid withdrawal amount!")

        elif self.get_balance() - amount >= self.minimum_balance:

            self.set_balance(self.get_balance() - amount)

            print("Savings withdrawal successful!")

        else:
            print("Minimum balance of 1000 must be maintained!")


# Create objects
account1 = BankAccount("Puja", "SBI101", 5000)

account2 = SavingsAccount("Rahul", "SBI102", 10000)


# Account 1 operations
print("===== NORMAL ACCOUNT =====")

account1.display_details()

account1.deposit(2000)

account1.withdraw(1000)

print("Final Balance:", account1.get_balance())


# Account 2 operations
print("\n===== SAVINGS ACCOUNT =====")

account2.display_details()

account2.deposit(3000)

account2.withdraw(5000)

account2.withdraw(8000)

print("Final Balance:", account2.get_balance())


# Total accounts
print("\nTotal Bank Accounts:", BankAccount.total_accounts)