"""
Although sets are unordered collections, you can easily iterate over their elements using a for loop. This allows you to process each unique item within the 
set.
"""
fruits = {"apple", "mango", "banana"}
# Simple for loop
for fruit in fruits:
    print(fruit)

for i, fruit in enumerate(fruits, start=1):
    print(f"{i}. {fruit}")