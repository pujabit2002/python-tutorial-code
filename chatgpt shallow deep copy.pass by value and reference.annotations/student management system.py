"""
Student Management System
Intermediate Level
Concepts: Nested dictionaries, shallow copy, deep copy, mutable objects, dictionary methods.
Problem statement
You are developing a Student Management System for a college. The system stores student details, marks, and enrolled courses.

Your original student records are:
Student ID	Name	Age	Marks	Courses
S101	Rahul	21	85, 90, 88	Python, SQL
S102	Priya	22	92, 89, 95	Java, Python
S103	Aman	20	78, 82, 80	C++, SQL
Part 1: Create original records
1. Create a nested dictionary containing all three students.
2. Each student should have:
   - Name
   - Age
   - Marks (list)
   - Courses (list)
Part 2: Shallow copy
3. Create a shallow copy of the student records.
4. Change Rahul's age to 23 in the copied dictionary.
5. Add 95 to Rahul's marks.
6. Add Machine Learning to Rahul's courses.
7. Change Priya's first mark to 96.
8. Print both dictionaries.
Part 3: Deep copy
9. Create a deep copy of the original student records.
10. Change Aman's age to 21.
11. Add 90 to Aman's marks.
12. Add Data Science to Aman's courses.
13. Remove SQL from Aman's courses.
14. Print both dictionaries.
Part 4: Understanding
15. Which modifications affected the original dictionary?
16. Why did shallow copy share nested objects?
17. Why did deep copy keep the records independent?
Important rules
- Use import copy.
- Use copy.copy() for shallow copy.
- Use copy.deepcopy() for deep copy.
- Use .append() and .remove() where required.
- Don't use any solution from the internet.
- Try to write the complete code yourself.
"""
students_details={
    "S101": {"Name":"Rahul", "Age":21, "Marks":[85,90,88], "courses":["Python", "SQL"]},
    "S102": {"Name":"Priya","Age":22, "Marks":[92,89,95], "Courses":["java", "Python"]},
    "S103": {"Name":"Aman", "Age":20, "Marks":[78,82,80],"Courses":["c", "SQL"]}
}
shallow_details=copy.copy(students_details)
students_details["S101"]["Age"]=23
students_details["S101"]
