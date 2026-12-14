#ye chatgpt ka question hai jisko se hme @classmethod ke baar mai sikhne ko mila
"""
Employee Management System
Beginner–Intermediate
Topics: Class Variables, Instance Variables, Objects, self, Constructor, Methods.

Problem Statement:

A company wants to develop an employee management system using Python OOP.

Create a class named Employee to store employee information.

Requirements:
1. Create a class named Employee.
2. Create two class variables:
   - company_name = "Google"
   - total_employees = 0
3. Create a constructor __init__().
4. Initialize these instance variables:
   - employee_name
   - employee_id
   - salary
5. Every time a new employee object is created, increase total_employees by 1.
6. Create a method display_details() to display employee information.
7. Create a class method display_total_employees() to display the total number of employees.
8. Create three employee objects and display their details.
"""
class Employee:
    company_name="Google"
    total_employees=0
    def __init__(self, employee_name:str, employee_id:int, salary:float):
        self.employee_name=employee_name
        self.employee_id=employee_id
        self.salary=salary
        Employee.total_employees=Employee.total_employees+1
    def display_details(self):
        print(f"Employee Name: {self.employee_name}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Salary: {self.salary}")
        print(f"Company Name: {Employee.company_name}") 
    @classmethod
    def display_total_employees(cls):
        print(f"Total Employees: {cls.total_employees}")
e1=Employee("Rahul", 101, 500000)
e2=Employee("Priya", 102, 600000)
e3=Employee("Amit", 103, 45000)
e1.display_details()
e2.display_details()
e3.display_details()
Employee.display_total_employees()