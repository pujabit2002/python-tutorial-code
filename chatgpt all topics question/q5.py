"""
List, Tuple and Set Operations
Intermediate to Advanced
Problem: You are given two lists. Write a Python program to perform different operations using lists, tuples, and sets.
Given data
list1 = [10, 20, 30, 40, 50, 20]
list2 = [30, 40, 50, 60, 70, 80]


Requirements
1. Find common elements between both lists.
2. Find all unique elements from both lists.
3. Find elements present in list1 but not in list2.
4. Remove duplicate elements from both lists.
5. Convert the final result into a tuple.
6. Find the maximum and minimum values.
7. Sort the final elements in descending order.
8. Create a new list containing the squares of all elements using list comprehension.
9. Calculate the sum and average of the elements.
10. Use functions to perform these operations.
"""

def find_common_elements(list1, list2):
    common = []

    for num in list1:
        if num in list2 and num not in common:
            common.append(num)

    return common


def find_unique_elements(list1, list2):
    unique = list(set(list1 + list2))
    return unique


def find_difference(list1, list2):
    difference = []

    for num in list1:
        if num not in list2:
            difference.append(num)

    return difference


def remove_duplicates(numbers):
    return list(set(numbers))


def calculate_statistics(numbers):
    maximum = max(numbers)
    minimum = min(numbers)
    total = sum(numbers)
    average = total / len(numbers)

    return maximum, minimum, total, average


# Given lists
list1 = [10, 20, 30, 40, 50, 20]
list2 = [30, 40, 50, 60, 70, 80]


# Find common elements
common = find_common_elements(list1, list2)

# Find unique elements
unique = find_unique_elements(list1, list2)

# Find difference
difference = find_difference(list1, list2)

# Remove duplicates
clean_list1 = remove_duplicates(list1)
clean_list2 = remove_duplicates(list2)

# Combine both lists without duplicates
final_list = list(set(list1 + list2))

# Convert list into tuple
final_tuple = tuple(final_list)

# Sort in descending order
sorted_list = sorted(final_list, reverse=True)

# List comprehension: squares
squares = [num ** 2 for num in sorted_list]

# Calculate statistics
maximum, minimum, total, average = calculate_statistics(final_list)


print("----- List Operations -----")

print("List 1:", list1)
print("List 2:", list2)

print("\nCommon Elements:", common)
print("Unique Elements:", unique)
print("List 1 - List 2:", difference)

print("\nList 1 Without Duplicates:", clean_list1)
print("List 2 Without Duplicates:", clean_list2)

print("\nFinal List:", final_list)
print("Final Tuple:", final_tuple)

print("\nDescending Order:", sorted_list)
print("Squares:", squares)

print("\nMaximum:", maximum)
print("Minimum:", minimum)
print("Sum:", total)
print("Average:", average)
