"""
Student Performance Analyzer

A teacher has collected marks of 10 students in a test:

[78, 85, 92, 45, 67, 89, 34, 95, 56, 73]

The teacher wants a report containing:
1. Display all students' marks.
2. Calculate the total marks.
3. Calculate the average marks.
4. Find the highest and lowest marks.
5. Count how many students passed (passing marks = 60).
6. Display the marks of students who failed.
7. Find the second-highest mark.
8. Display all marks in descending order.
"""
def collected_10marks_student(marks):
    print(marks)
    total=0
    n=len(marks)
    for i in marks:
        total=total+i
    print(f"Total: {total}")
    average=total/n
    print(f"average: {average}")

    maxi=max(marks)
    print(f"highest marks: {maxi}")
    mini=min(marks)
    print(f"Lowest marks{mini}")

    count=0
    for i in range(0,n):
        if marks[i]>=60:
            count=count+1
    print(f" total {count} students pass")

    count1=0
    for x in range(0,n):
        if marks[x]<60:
            print(f"failed stuedent marks: {x}")

    new_list=sorted(marks)
    second_highest=new_list[-2]
    print(second_highest)

    new_list1=sorted(marks)
    print(new_list1)
marks_of_10=collected_10marks_student([78, 85, 92, 45, 67, 89, 34, 95, 56, 73])
print(f"Marks of 10th student :{marks_of_10}")
collected_10marks_student([23,75,83,58,96,42,85,45])
collected_10marks_student([85,79,59,6986,39,49])