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