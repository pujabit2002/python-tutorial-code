"""set operation:-sets are powerful tools for performing mathematical set operations. The two most common operations are union and intersection, which allow you to 
combine or find common elements between sets."""

"""
Union (| or .union())
The union of two sets includes all unique elements present in either set, 
effectively combining them without duplicates.
"""
a={1,2,3,4}
b={3,4,5,6}
#using the | operator
print(a|b)
#using the union() method
print(a.union(b))

"""
Intersection (& or .intersection())
The intersection of two sets consists of only the elements that are common 
to both sets.
"""
c={1,2,3,4}
d={3,4,5,6}
# using the & operator
print(a&b)
#using the intersection() method
print(a.intersection(b))


#Real-world Application: Student Records
math_students    = {"Rahul", "Priya", "Karan", "Sana"}
science_students = {"Priya", "Karan", "Aman"}
print("Students in BOTH Math and Science:")
print(math_students & science_students)

print("\nStudents in EITHER Math OR Science:")
print(math_students | science_students)