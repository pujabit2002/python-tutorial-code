"""
Employee Salary Management System
Intermediate Level
 Inheritance + super() + Method Overriding

1. Real-world problem
Imagine you are developing an Employee Management System for a software company.

The company has two types of employees:
1. Permanent Employees
2. Contract Employees
Both types of employees share some common information, such as their name, employee ID, and department.

However, their salary calculation methods are different.

Your task is to develop this system using Python OOP and Inheritance.
2. Your task
Step 1: Create a Parent Class – Employee
Create a class named Employee.

Attributes:
- name – Employee's name.
- employee_id – Unique employee ID.
- department – Employee's department.
Methods:
1. display_details()
   - Display employee name.
   - Display employee ID.
   - Display department.
2. calculate_salary()
   - Return the basic salary.
   - For this problem, assume the basic salary is provided when creating the employee.
Step 2: Create a Child Class – PermanentEmployee
Inherit the Employee class.

Additional attributes:
- basic_salary
- bonus
Requirements:
1. Use super() to initialize the parent-class attributes.
2. Create a constructor for the child class.
3. Override the calculate_salary() method.
4. Calculate the final salary using:
        Final Salary = Basic Salary + Bonus

Step 3: Create Another Child Class – ContractEmployee
Inherit the Employee class.

Additional attributes:
- daily_wage
- working_days
Requirements:
1. Use super() to initialize the parent-class attributes.
2. Create a constructor for the child class.
3. Override the calculate_salary() method.
4. Calculate the final salary using:

        Final Salary = Daily Wage *times Working Days

3. Create objects
Use the following information:
employee1 = PermanentEmployee(    "Puja", 101, "AI", 50000, 10000)
employee2 = ContractEmployee(    "Rahul", 102, "Development", 2000, 22)


"""




class Employee:
    def __init__(self,name:str,employee_id:int, department:str):
        self.name=name
        self.employee_id=employee_id
        self.department=department
    def display_details(self):
        print(f"Employee name : {self.name}")
        print(f"Employee id : {self.employee_id}")
        print(f"Display department : {self.department}")
    def calculate_salary(self):
        pass
class PermanentEmployee(Employee):
    def __init__(self, basic_salary:int, bonus:int, name:str,employee_id:int,department:str):
        super().__init__(name, employee_id, department)
        self.basic_salary=basic_salary
        self.bonus=bonus

    def calculate_salary(self):
        return self.basic_salary+self.bonus

    def display_details(self):
        super().display_details()
        print("Employee Type Permanent")
        print(f"Monthly Salary: {self.calculate_salary()}")
class ContractEmployee(Employee):
    def __init__(self, name:str, employee_id:int, department:str,daily_wage:int,working_days:int):
        super().__init__(name,employee_id,department)
        self.daily_wage=daily_wage
        self.working_days=working_days
    def calculate_salary(self):
        return self.daily_wage*self.working_days
    def display_details(self):
        super().display_details()
        print("contract Type Employment")
        print(f"Monthly salry: {self.calculate_salary()} ")
employee1=PermanentEmployee(50000,10000,"kumu",1,"AI")
employee2=ContractEmployee("Kupu", 2, "ML", 2000,22)
    
employee1.display_details()
print()
employee2.display_details()