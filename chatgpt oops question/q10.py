"""
Employee Management System
OOP Practice – Encapsulation, Getter, Setter & Class Variables
Create a class called Employee.
Requirements
1. Create a class variable company_name = "Google".
2. Create a class variable total_employees = 0.
3. Create a constructor (__init__) accepting:
   - name
   - employee_id
   - salary
4. Store these as instance variables.
5. Make salary a private variable (__salary).
6. Increase total_employees whenever a new employee object is created.
7. Create a getter method get_salary() to access salary.
8. Create a setter method set_salary() to update salary.
9. Salary cannot be negative.
10. Create a method display_details() to display employee information.
11. Create a class method to display the total number of employees.
"""
class Employee:
    company_name="Google"
    total_employees=0
    def __init__(self,name:str, employee_id:int, salary:int):
        self.name=name
        self.employee_id=employee_id
        self.__salary=salary
        Employee.total_employees+=1
    def get_salary(self):
        return self.__salary
    def set_salary(self, new_salary):
        if new_salary<0:
            print("Invalid salry")
        else:
            self.__salary=new_salary
    def display_details(self):
        print(f"Company Name: {Employee.company_name}")
        print(f"Employee Name: {self.name}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Salary= {self.get_salary()}")
    @classmethod
    def display_total_employee(cls):
        print(f"Total employee:{cls.total_employees}")

e1=Employee("Puja", 101, 40000)
e2=Employee("Rahul", 102, 50000)
e3=Employee("Aman", 103, 35000)
e1.set_salary(45000)
e2.set_salary(55000)
e3.set_salary(65000)
e1.display_details()
e2.display_details()
e3.display_details()
Employee.display_total_employee()
