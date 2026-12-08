"""
Even, Odd, Positive or Negative
Write a Python program that takes one integer from the user.

Requirements:
1. Check whether the number is positive, negative or zero.
2. Check whether the number is even or odd.
3. Use if-elif-else.
4. Use the modulus operator %
"""

num=int(input("Enter the number"))
if num>0:
    print("Positive")
elif num<0:
    print("negative")
else:
    print("number is zero")
if num%2==0:
    print("even")
else:
    print('odd')