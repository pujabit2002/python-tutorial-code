"""
Employee Management System
Difficulty: Advanced
A company wants to build an Employee Management System using Python OOP.

Create a program with the following requirements:
Scenario
The company has two types of employees:
- Regular Employee
- Manager
Requirements
1. Create a parent class Employee:
- Class variable: company_name = "Tech Solutions"
- Class variable: total_employees = 0
- Constructor should initialize:
  - employee_id
  - name
  - salary (private variable)
- Increase total_employees whenever a new employee is created.
- Create getter and setter methods for salary.
- Create a display_details() method.
2. Create a child class Manager:
- Inherit from the Employee class.
- Add an instance variable department.
- Add an instance variable team_size.
- Use super().__init__() to initialize the parent class variables.
- Override the display_details() method.
- Use super() inside the overridden method to reuse the parent's display functionality.
3. Create objects:

Create:
- Two regular employees.
- Two managers.
4. Test these operations:
- Display details of all employees.
- Update one employee's salary using the setter.
- Update one manager's salary.
- Display the total number of employees.
"""

class Employee:
    company_name = "Tech Solutions"
    total_employees = 0

    def __init__(self, employee_id: str, name: str, salary: int):
        self.employee_id = employee_id
        self.name = name
        self.__salary = salary

        Employee.total_employees += 1

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
        else:
            print("Invalid salary! Salary must be greater than zero.")
    def display_details(self):
        print("\n----- Employee Details -----")
        print(f"Company: {Employee.company_name}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Name: {self.name}")
        print(f"Salary: ₹{self.get_salary()}")



class Manager(Employee):
    def __init__(self, employee_id: str, name: str, salary: int,
                 department: str, team_size: int):
        super().__init__(employee_id, name, salary)
        self.department = department
        self.team_size = team_size

    def display_details(self):
        print("\n----- Manager Details -----")
        super().display_details()
        print(f"Department: {self.department}")
        print(f"Team Size: {self.team_size}")

emp1 = Employee("E101", "Puja", 40000)
emp2 = Employee("E102", "Rahul", 45000)
manager1 = Manager("M101", "Amit", 80000, "AI Engineering", 10)
manager2 = Manager("M102", "Priya", 90000, "Data Science", 15)
emp1.display_details()
emp2.display_details()
manager1.display_details()
manager2.display_details()
emp1.set_salary(50000)

manager1.set_salary(100000)
print("\n----- Updated Salaries -----")
print(f"{emp1.name}: ₹{emp1.get_salary()}")
print(f"{manager1.name}: ₹{manager1.get_salary()}")
print("\nTotal Employees:", Employee.total_employees)