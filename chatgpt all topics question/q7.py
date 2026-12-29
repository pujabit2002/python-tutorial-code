"""
Dictionary-Based Employee Management System
Topics covered:
- Dictionaries
- Nested dictionaries
- Lists and tuples
- Sets
- Functions
- for loop and while loop
- Conditional statements
- Dictionary methods: keys(), values(), items(), get(), update(), pop()
- Exception handling
Problem Statement
You are developing an Employee Management System for a company.

Each employee has:
- Employee ID
- Employee name
- Department
- Salary
- Skills
Your task is to create a program that performs the following operations:
1. Add a new employee.
2. Display all employees.
3. Search for an employee using Employee ID.
4. Update an employee's salary.
5. Delete an employee.
6. Display all department names without duplicates.
7. Find the employee with the highest salary.
8. Calculate the average salary.
9. Display all employees belonging to a particular department.
10. Exit the program.
"""

employees = {
    "E101": {
        "name": "Puja",
        "department": "AI",
        "salary": 60000,
        "skills": ["Python", "Machine Learning"]
    },
    "E102": {
        "name": "Rahul",
        "department": "Data Science",
        "salary": 50000,
        "skills": ["Python", "SQL"]
    },
    "E103": {
        "name": "Aman",
        "department": "AI",
        "salary": 70000,
        "skills": ["Python", "Deep Learning"]
    }
}


# 1. Add Employee
def add_employee():
    emp_id = input("Enter Employee ID: ")

    if emp_id in employees:
        print("Employee already exists!")
        return

    name = input("Enter Employee Name: ")
    department = input("Enter Department: ")
    salary = int(input("Enter Salary: "))

    skills = input("Enter Skills separated by comma: ").split(",")

    employees[emp_id] = {
        "name": name,
        "department": department,
        "salary": salary,
        "skills": skills
    }

    print("Employee added successfully!")


# 2. Display All Employees
def display_employees():
    if not employees:
        print("No employees found!")
        return

    for emp_id, details in employees.items():
        print("\nEmployee ID:", emp_id)
        print("Name:", details["name"])
        print("Department:", details["department"])
        print("Salary:", details["salary"])
        print("Skills:", details["skills"])


# 3. Search Employee
def search_employee():
    emp_id = input("Enter Employee ID: ")

    employee = employees.get(emp_id)

    if employee:
        print("Employee Details:", employee)
    else:
        print("Employee not found!")


# 4. Update Salary
def update_salary():
    emp_id = input("Enter Employee ID: ")

    if emp_id in employees:
        salary = int(input("Enter New Salary: "))
        employees[emp_id].update({"salary": salary})
        print("Salary updated successfully!")
    else:
        print("Employee not found!")


# 5. Delete Employee
def delete_employee():
    emp_id = input("Enter Employee ID: ")

    if emp_id in employees:
        employees.pop(emp_id)
        print("Employee deleted successfully!")
    else:
        print("Employee not found!")


# 6. Display Unique Departments
def unique_departments():
    departments = {
        employee["department"]
        for employee in employees.values()
    }

    print("Departments:", departments)


# 7. Find Highest Paid Employee
def highest_salary():
    if not employees:
        print("No employees found!")
        return

    highest = max(
        employees.items(),
        key=lambda item: item[1]["salary"]
    )

    print("Highest Paid Employee:", highest[1]["name"])
    print("Salary:", highest[1]["salary"])


# 8. Calculate Average Salary
def average_salary():
    if not employees:
        print("No employees found!")
        return

    salaries = [
        employee["salary"]
        for employee in employees.values()
    ]

    average = sum(salaries) / len(salaries)

    print("Average Salary:", average)


# 9. Search by Department
def search_department():
    department = input("Enter Department Name: ")

    found = False

    for emp_id, employee in employees.items():
        if employee["department"].lower() == department.lower():
            print(emp_id, employee)
            found = True

    if not found:
        print("No employee found in this department!")


# Main Menu
while True:

    print("\n===== EMPLOYEE MANAGEMENT SYSTEM =====")
    print("1. Add Employee")
    print("2. Display Employees")
    print("3. Search Employee")
    print("4. Update Salary")
    print("5. Delete Employee")
    print("6. Unique Departments")
    print("7. Highest Salary")
    print("8. Average Salary")
    print("9. Search by Department")
    print("10. Exit")

    try:
        choice = int(input("Enter Your Choice: "))

        if choice == 1:
            add_employee()

        elif choice == 2:
            display_employees()

        elif choice == 3:
            search_employee()

        elif choice == 4:
            update_salary()

        elif choice == 5:
            delete_employee()

        elif choice == 6:
            unique_departments()

        elif choice == 7:
            highest_salary()

        elif choice == 8:
            average_salary()

        elif choice == 9:
            search_department()

        elif choice == 10:
            print("Thank you!")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number!")