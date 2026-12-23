"""try:
    num=int(input("Enter a number"))
    result=100/num
    print(result)
except ValueError:
    print("That's not a valid number.")
except ZeroDivisionError:
    print("You Can't divide by zero.")"""
"""
iska 1st output:-
Enter a number0
You Can't divide by zero.

iska 2nd output:-
Enter a number7
14.285714285714286

iska 3rd output:-
Enter a numberjkupu
That's not a valid number.

"""


#2nd method
try:
    num=int(input("Enter number = "))
    reult=100/num
    print(reult)
except (ValueError, ZeroDivisionError):
    print("Invalid input. Try again")