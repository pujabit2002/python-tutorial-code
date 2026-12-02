"""
Q95. Read a sentence from the user. Count and print the total number of 
vowels (a, e, i, o, u, case-insensitive) present in it, using a for loop. (HW)
"""
print_details="Puja kumari is a coder"
total=0
count=0
for ch in print_details:
    if ch in "aeiouAEIOU":
        total=total+1
print(total)
for ch in print_details:
    count=count+1
print(count)