"""
Employee Salary Analysis

A company has the following employee salaries:

[25000, 35000, 45000, 30000, 55000, 65000, 40000, 75000]

The HR department needs:
1. Display all salaries.
2. Calculate the total salary expense.
3. Calculate the average salary.
4. Find the highest and lowest salary.
5. Count employees earning more than ₹40,000.
6. Display employees earning less than ₹35,000.
7. Increase every employee's salary by 10%.
8. Display the updated salary list.
"""

employee_salary=[25000,35000,45000,30000,55000,65000,40000,75000]
print(employee_salary)
total=0
n=len(employee_salary)
for i in range(0,n):
    total=total+employee_salary[i]
print(f"Total salary expense {total}")

average_salary=total/n
print(f"Average salry: {average_salary}")

maxi=max(employee_salary)
print(f"Highest salary : {maxi}")

mini=min(employee_salary)
print(f"lowest salary: {mini}")

count=0
for i in employee_salary:
    if i>=40000:
        count=count+i
print(f"more than 40000: {count}")

count1=0
for i in employee_salary:
    if i<35000:
        print(f"Employee earning less than :  {i}")


for y in employee_salary:
    percentage=y/100
    increase=y+percentage
    print(f"Increase employee salary by 10% = {increase}")  

  