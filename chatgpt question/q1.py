"""
Q1. Student Marks Analysis

You are given the marks of 5 students:

85, 90, 75, 90, 85
- Store all marks.
- Calculate the total and average marks.
- Find the highest and lowest marks.
- Display all unique marks.

"""
marks=[85,90,75,90,85]
n=len(marks)
total=0
maxi=max(marks)
mini=min(marks)
for i in range(0,n):
    total=total+marks[i]
print(f"total:-{total}, average:-{total/3:.2f}, maximum number:-{maxi}, minimum number={mini}")

my_set=set(marks)
my_list=list(my_set)
print(my_list)