"""
Bank Account Management System
Difficulty: Intermediate
Create a Python program for a bank account management system.

Scenario:

A bank wants to manage customer accounts. Each customer has an account number, name, and balance.

Your task is to create a BankAccount class with the following requirements:
1. Create a class variable bank_name = "State Bank of India".
2. Create a class variable total_accounts = 0.
3. Use a constructor to initialize:
   - account_number
   - customer_name
   - balance
4. Make balance a private variable.
5. Increase total_accounts whenever a new account is created.
6. Create a deposit() method that adds money to the account.
7. Create a withdraw() method that withdraws money only if sufficient balance is available.
8. Create a getter method to access the balance.
9. Create a setter method to update the balance, but do not allow a negative balance.
10. Create a display_details() method to display customer information.
"""
class BankAccount:
    bank_name="State Bank Of India"
    total_accounts=0
    def __init__(self, account_number:int, customer_name:str, balance:float):
        self.account_number=account_number
        self.customer_name=customer_name
        self.__balance=balance
        BankAccount.total_accounts+=1
    def get_balance(self):
        return self.__balance
    def set_balance(self, balance):
        if balance>=0:
            self.__balance=balance
        else:
            print("Invalid balance! Balance cannot be negative.")
    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print(f"{amount} deposited successfully")
        else:
            print("Deposit amount must be greater than zero.")
    def withdraw(self,amount):
        if amount>0 and amount<=self.__balance:
            self.__balance-=amount
            print(f"{amount} withdrawn amount")
        else:
            print("invalid amount")
    def display_details(self):
        print("\n----- Account Details -----")
        print(f"Bank Name: {BankAccount.bank_name}")
        print(f"Account Number: {self.account_number}")
        print(f"Customer Name: {self.customer_name}")
        print(f"Balance: ₹{self.get_balance()}")


# Creating three objects
account1 = BankAccount(101, "Puja", 10000)
account2 = BankAccount(102, "Rahul", 15000)
account3 = BankAccount(103, "Amit", 20000)

# Display account details
account1.display_details()
account2.display_details()
account3.display_details()

# Deposit money
account1.deposit(5000)

# Withdraw money
account1.withdraw(2000)

# Update balance using setter
account1.set_balance(12000)

# Get updated balance
print("\nUpdated Balance:", account1.get_balance())

# Total accounts
print("Total Accounts:", BankAccount.total_accounts)



