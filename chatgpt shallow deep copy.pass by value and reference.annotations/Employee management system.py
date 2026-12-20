"""
Employee Management System
Intermediate
A company maintains employee records using a nested dictionary.

The records contain:
Employee ID	Name	Salary	Skills
E101	Rahul	50,000	Python, SQL
E102	Priya	60,000	Java, AWS
E103	Aman	45,000	C++, Excel
Your tasks:
1. Create a nested dictionary for all employees.
2. Create a shallow copy of the employee records.
3. Increase Rahul's salary to 55,000 in the copied dictionary.
4. Add Django to Rahul's skills in the copied dictionary.
5. Print the original and shallow-copied dictionaries.
6. Create a deep copy of the original employee records.
7. Change Priya's salary to 65,000 in the deep copy.
8. Add Machine Learning to Priya's skills in the deep copy.
9. Print all three dictionaries.
10. Explain which changes affect the original dictionary and why.
"""
import copy
employee={
    "E101":{"name":"Rahul", "salary":50000,"skills": ["Python" ,"SQL"]},
    "E102":{"name":"Priya", "salary":60000, "skills":["Java", "AWS"]},
    "E103":{"name":"Aman", "salary":45000, "skills":["c", "Excel"]},
}
shallow_employee=copy.copy(employee)
shallow_employee["E101"]["salary"]=55000
shallow_employee["E101"]["skills"].append("Django")
print("Original after shallow copy modification")
print(employee)
print("\nShalloe copy:")
print(shallow_employee)

deep_copy=copy.deepcopy(employee)
deep_copy["E102"]["salary"]=65000
deep_copy["E102"]["skills"].append("Machine learning")
print("\nOriginal after deep copy modification:")
print(employee)
print("\nDeep Copy:")
print(deep_copy)