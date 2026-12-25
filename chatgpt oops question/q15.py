"""
Employee Management System
Intermediate – Inheritance + super()
Create a parent class Employee.

Requirements:
1. Create an Employee class.
2. Create a constructor with:
   - employee_id
   - name
   - salary
3. Create a method display_employee() to display employee details.
4. Create a child class Manager that inherits from Employee.
5. Create a constructor in Manager.
6. Add two additional attributes:
   - department
   - team_size
7. Use super() to initialize parent attributes.
8. Create a method display_manager() to display all details.
9. Create an object and call the method.
Expected output:
Employee ID: E101
Name: Puja
Salary: 60000
Department: AI Engineering
Team Size: 10
"""

class Employee:
    def __init__(self,employee_id, name,salary):
        self.employee_id=employee_id
        self.name=name
        self.salary=salary
    def display_employee(self):
        print(f"Employee ID: {self.employee_id}")
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")
class Manager(Employee):
    def __init__(self, employee_id, name, salary, department,team_size):
        super().__init__(employee_id, name,salary)
        self.department=department
        self.team_size=team_size
    def display_manager(self):
        self.display_employee()
        print(f"Department: {self.department}")
        print(f"Team size: {self.team_size}")
employee=Manager("E101", "Puja", 60000, "AI Engineering", 10)
employee.display_manager()