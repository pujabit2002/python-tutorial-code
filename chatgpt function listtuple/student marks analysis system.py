"""
Student Marks Analysis System
Imagine you are developing a student result management system for a school.

A teacher has recorded the marks of 10 students in a Mathematics examination.
marks = [78, 85, 92, 45, 67, 89, 34, 95, 56, 73]


The school wants to analyze the students' performance.

Your task is to write a Python program that performs the following operations:
1. Calculate the total marks obtained by all 10 students.
2. Calculate the average marks.
3. Find the highest marks.
4. Find the lowest marks.
5. Count how many students passed (passing marks = 40).
6. Count how many students failed.
7. Create a new list containing only students who scored 80 or above.
8. Sort all students' marks in descending order.
9. Find the second-highest marks.
10. Calculate the percentage of students who passed.
"""

marks=[78, 85, 92, 45, 67, 89, 34, 95, 56, 73]

#Calculate the total marks obtained by all 10 students.
total=0
for i in range(0,len(marks)):
    total=total+marks[i]
print(total)

#Calculate the average marks
total1=sum(marks)
print(total/len(marks))

#Find the highest marks.
maxi=max(marks)
print(f"Maximum marks = {maxi}")

#Find the lowest marks.
mini=min(marks)
print(f"Minimum marks = {mini}")

#Count how many students passed (passing marks = 40)
count=0
for i in range(0,len(marks)):
    if marks[i]>=40:
        count=count+1
print(count)

#Count how many students failed
count1=0
for i in range(0,len(marks)):
    if marks[i]<40:
        count1=count1+1
print(count1)

#7. Create a new list containing only students who scored 80 or above.
new_list=[]
for i in range(0,len(marks)):
    if marks[i]>=80:
        new_list.append(marks[i])
print(new_list)

#8. Sort all students' marks in descending order.
marks1=[78, 85, 92, 45, 67, 89, 34, 95, 56, 73]
marks1.sort(reverse=True)
print(marks1)

#9. Find the second-highest marks.
second_highest = marks1[1]
print(second_highest)


#10. 10. Calculate the percentage of students who passed.
total1=0
for i in range(0,len(marks1)):
    if marks1[i]>=40:
        total1=total1+1
        pass_percentage=(total1/len(marks1))*100
print(pass_percentage)
