"""
Student Marks Management
Concepts: Nested lists, shallow copy, deep copy.

A school maintains student records containing student names and their subject marks.

The original student records contain:
- Rahul: Python – 80, Mathematics – 85, English – 90
- Priya: Python – 75, Mathematics – 88, English – 92
- Aman: Python – 60, Mathematics – 70, English – 80
Your tasks:
1. Create a shallow copy of the student records.
2. Change Rahul's Python marks to 100 in the copied records.
3. Check whether Rahul's marks also change in the original records.
4. Create a deep copy of the original student records.
5. Change Priya's Mathematics marks to 95 in the deep copy.
6. Check whether the original records are affected.
7. Explain the difference between shallow copy and deep copy based on your output.
"""

import copy
studnets=[
    ["Rahul", [80,85,90]],
    ["Priya",[75,88,92]],
    ["Aman",[60,70,80]]
]
#1. Shallow Copy
shallow_students=copy.copy(studnets)
#Modify Rahul's Python marks
shallow_students[0][1][0]=100
print("Original after shallow copy modification")
print(studnets)
print("shallow copy")
print(shallow_students)

deep_students=copy.deepcopy(studnets)
deep_students[1][1][1]=95
print("\nOriginal after deep copy modification:")
print(studnets)
print("Deep Copy:")
print(deep_students)
