"""
age=int(input("Enter age"))
if age>=18:
    print("Adult")
else:
    print("Not Adult")
output:-
Enter age 29
Adult
"""

#hmm padhene ValueError -> matlab ki agar hmm usko int bole aaur hmm usko string de rahe hai tho ValueError dega.
age=int(input("Enter age: "))
if age>=18:
    print("Adult")
else:
    print("Not Adult")

#isko age input age mai string(abc) dete hai tho wo ValueError dega
"""
output:
Enter age: abc
Traceback (most recent call last):
  File "d:\MTech2027-29\python-tutorial-code\18.exception handling\1. basic.py", line 13, in <module>
    age=int(input("Enter age: "))
        ^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: invalid literal for int() with base 10: 'abc' 
"""

