"""
Number Analysis Challenge
Intermediate Level
Problem: Write a Python program that takes an integer from the user and performs different mathematical operations.
Requirements
1. Take an integer as input.
2. Check whether the number is positive, negative, or zero.
3. Check whether the number is even or odd.
4. Calculate the sum of its digits.
5. Reverse the number.
6. Check whether the number is a palindrome.
7. Check whether the number is prime.
8. Use a while loop for digit operations.
9. Use a for loop for prime checking.
10. Use functions to perform individual operations.
11. Handle invalid input using exception handling.
"""

def check_positive_negative(num):
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"


def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    return "Odd"


def sum_of_digits(num):
    num = abs(num)
    total = 0

    while num > 0:
        digit = num % 10
        total += digit
        num //= 10

    return total


def reverse_number(num):
    sign = -1 if num < 0 else 1
    num = abs(num)
    reverse = 0

    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num //= 10

    return reverse * sign


def check_palindrome(num):
    if num < 0:
        return False

    return num == reverse_number(num)


def check_prime(num):
    if num <= 1:
        return False

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False

    return True


try:
    number = int(input("Enter an integer: "))

    print("\n----- Number Analysis -----")

    print("Number Type:", check_positive_negative(number))
    print("Even or Odd:", check_even_odd(number))
    print("Sum of Digits:", sum_of_digits(number))
    print("Reversed Number:", reverse_number(number))

    print("Palindrome:", "Yes" if check_palindrome(number) else "No")

    print("Prime Number:", "Yes" if check_prime(number) else "No")

except ValueError:
    print("Invalid input! Please enter a valid integer.")
