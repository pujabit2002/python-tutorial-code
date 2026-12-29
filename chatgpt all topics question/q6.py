"""
List, Tuple and Set Operations
Topics covered:
- Lists and tuples
- Sets
- List comprehension
- append() and remove()
- sort() and sorted()
- Set union, intersection and difference
- Functions
- sum(), max(), min()
Problem Statement
You are developing a student marks analysis system.

You have two lists containing students' marks:
list1 = [10, 20, 30, 40, 50, 20]
list2 = [30, 40, 50, 60, 70, 80]


Perform the following operations:
1. Find common elements in both lists.
2. Find all unique elements.
3. Find elements present in list1 but not in list2.
4. Remove duplicate elements from both lists.
5. Convert the lists into sets.
6. Combine both lists without duplicates.
7. Convert the combined list into a tuple.
8. Sort the combined list in descending order.
9. Create a new list containing the squares of all elements.
10. Calculate the sum, average, maximum and minimum values.
"""

list1 = [10, 20, 30, 40, 50, 20]
list2 = [30, 40, 50, 60, 70, 80]


# 1. Find common elements
def common_elements(a, b):
    return list(set(a) & set(b))


# 2. Find all unique elements
def unique_elements(a, b):
    return list(set(a) | set(b))


# 3. Find elements in list1 but not list2
def difference_elements(a, b):
    return list(set(a) - set(b))


# 4. Remove duplicates
def remove_duplicates(a):
    return list(set(a))


# 5. Convert lists into sets
set1 = set(list1)
set2 = set(list2)


# 6. Combine both lists without duplicates
combined_list = list(set1 | set2)


# 7. Convert combined list into tuple
combined_tuple = tuple(combined_list)


# 8. Sort in descending order
sorted_list = sorted(combined_list, reverse=True)


# 9. Create a list of squares
squares = [num ** 2 for num in combined_list]


# 10. Calculate statistics
total = sum(combined_list)
average = total / len(combined_list)
maximum = max(combined_list)
minimum = min(combined_list)


# Display results
print("Common Elements:", common_elements(list1, list2))
print("Unique Elements:", unique_elements(list1, list2))
print("Difference:", difference_elements(list1, list2))
print("List 1 Without Duplicates:", remove_duplicates(list1))
print("List 2 Without Duplicates:", remove_duplicates(list2))

print("Set 1:", set1)
print("Set 2:", set2)

print("Combined List:", combined_list)
print("Combined Tuple:", combined_tuple)
print("Descending Order:", sorted_list)
print("Squares:", squares)

print("Total:", total)
print("Average:", average)
print("Maximum:", maximum)
print("Minimum:", minimum)