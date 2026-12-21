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
