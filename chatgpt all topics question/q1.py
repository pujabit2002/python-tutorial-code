"""
Student Performance Management System
Problem:

Create a Python program to manage a student's academic performance.

Requirements:
1. Take the student's name, roll number, and marks in five subjects from the user.
2. Store all five marks in a list.
3. Calculate:
   - Total marks
   - Average marks
   - Highest marks
   - Lowest marks
4. Assign a grade based on average marks:
   - 90 or above → A
   - 75–89 → B
   - 60–74 → C
   - 40–59 → D
   - Below 40 → Fail
5. Create a function to calculate the average.
6. Display all information using formatted strings.
7. Handle invalid input using exception handling.
"""


def calculate_average(marks):
    return sum(marks) / len(marks)


try:
    student_name = input("Enter student name: ")
    roll_number = int(input("Enter roll number: "))

    marks = []

    print("\nEnter marks of 5 subjects:")

    for i in range(5):
        mark = float(input(f"Subject {i + 1}: "))

        if mark < 0 or mark > 100:
            print("Marks must be between 0 and 100.")
            break

        marks.append(mark)

    if len(marks) == 5:
        total = sum(marks)
        average = calculate_average(marks)
        highest = max(marks)
        lowest = min(marks)

        if average >= 90:
            grade = "A"
        elif average >= 75:
            grade = "B"
        elif average >= 60:
            grade = "C"
        elif average >= 40:
            grade = "D"
        else:
            grade = "Fail"

        print("\n----- Student Result -----")
        print(f"Student Name: {student_name}")
        print(f"Roll Number: {roll_number}")
        print(f"Total Marks: {total}")
        print(f"Average Marks: {average:.2f}")
        print(f"Highest Marks: {highest}")
        print(f"Lowest Marks: {lowest}")
        print(f"Grade: {grade}")

except ValueError:
    print("Invalid input! Please enter valid numbers.")

