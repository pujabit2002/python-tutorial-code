"""
Student Marks Management System
Scenario:

You are developing a Student Marks Management System. You have a list containing marks of 10 students.

Perform the following operations:

Tasks:
1. Create a list containing marks of 10 students.
2. Display the total number of students using a built-in function.
3. Display the first, last, and third student's marks using indexing.
4. Update the marks of the fifth student.
5. Extract the marks of the first five students using slicing.
6. Iterate through the list using a while loop and display each student's marks.
7. Iterate through the list using a for loop.
8. Use enumerate() to display each student's roll number and marks.
9. Add a new student's marks using append().
10. Insert a student's marks at the third position using insert().
11. Remove the last student's marks using pop().
12. Remove a particular student's marks using remove().
13. Sort the marks in ascending order using sort().
14. Create a new sorted list in descending order using sorted().
15. Reverse the original list using reverse().
16. Find the index of a particular mark using index().
17. Count how many students scored 80 marks using count().
18. Check whether 90 marks exist in the list using the membership operator.
19. Use list comprehension to create a new list containing only students who scored 60 or more.
Important: Try to complete all 19 tasks in one Python program
"""
marks=[34,45,76,89,34,69,40,20,45,29]
total=sum(marks)
print(f"Total = {total}")
print(marks[0])
print(marks[-1])
print(marks[2])
marks[4]=89
print(marks)
print(marks[0:5])
n=len(marks)
i=0
while i<n:
    print(marks[i],end=" ")
    i=i+1
print()
for i in range(0,n):
    print(marks[i], end=" ")
print()
for roll_no, marks in enumerate(marks, start=1):
    print(f"Roll no : {roll_no}, Marks:{marks}")
print()
marks=[34,45,76,80,34,69,40,20,45,29]
marks.append(40)
print(marks)
marks.insert( 2,56)
print(marks)
print(marks.pop())
marks.remove(69)
print(marks)
#13  
#marks.sort() modifies list
#sorted(marks) create a new list
marks.sort()
print(marks)
new_lsit=sorted(marks,reverse=True)
print(new_lsit)
marks.reverse()
print(f"Reversed list ", marks)
#16
print(marks.index(45))
print(marks.count(80))
target=int(input("Enter the number: "))
if target in marks:
    print("Yes target exits")
else:
    print("Target not exits")
#
marks=[34,45,76,80,34,69,40,20,45,29]
n=len(marks)
new_list=[i for i in marks if i>=60]
print(new_list)