#ZeroDivision Error 
"""
print(10/0)

iska output:- 
Traceback (most recent call last):
  File "d:\MTech2027-29\python-tutorial-code\18.exception handling\2.basic2.py", line 3, in <module>
    print(10/0)
          ~~^~
ZeroDivisionError: division by
"""



#2nd method
"""
num1=int(input("Enter number 1 = "))
num2=int(input("Enter number 2 = "))
print(f"num1/num2 = {num1/num2}")"""
"""
iska 1st output:-
Enter number 1 = 67
Enter number 2 = 44
num1/num2 = 1.5227272727272727

iska 2nd output:-
Enter number 1 = 10
Enter number 2 = 0
Traceback (most recent call last):
  File "d:\MTech2027-29\python-tutorial-code\18.exception handling\2.basic2.py", line 18, in <module>
    print(f"num1/num2 = {num1/num2}")
                         ~~~~^~~~~
ZeroDivisionError: division by zero
"""
#yaha par ZeroDivision errror de raha hai jab hmm 0(zero) se divide kr rahe hai. tho hmm isko try except ke ubder daal dete hai.abs


#3rd method
"""
try:
    num1=int(input("Enter number 1 = "))
    num2=int(input("Enter number2 = "))
    print(f"num1/num2 = {num1/num2}")
except:
    print("some error ocured")
"""
"""
iska 1st output:
Enter number 1 = 10
Enter number2 = 0
some error ocured

iska 2nd output:-
Enter number 1 = 10
Enter number2 = dfd
some error ocured
"""
# ab hmko par ye sochna hai ki hmm 0(zero) se divide karte hai some error occured print kartahai aur agar output ke Enter number mai string bhi deta hai tho some error occured print karta hai.a
#tho mai kuch aise likhu ki kuch proper dekhaye tho iss case ke liye hmm niche code likh rahe hai

#4th method
"""
try:
    num1=int(input("Enter number 1 = "))
    num2=int(input("Enter number 2 = "))
    print(f"num1/num2 = {num1/num2}")
except ZeroDivisionError:
    print("cannt divide by zero, please enter proper integers")
"""
"""
iska 1st output:
Enter number 1 = 10
Enter number 2 = 0
cannt divide by zero, please enter proper integers

iska 2nd output:-
Enter number 1 = 10
Enter number 2 = dfre
Traceback (most recent call last):
  File "d:\MTech2027-29\python-tutorial-code\18.exception handling\2.basic2.py", line 64, in <module>
    num2=int(input("Enter number 2 = "))
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: invalid literal for int() with base 10: 'dfre' 
"""

# hmm ZeroDivisionError ko handle kr raha hu but ValueError ko handle nhi kr raha hai tho iske liye niche code hai
#5th methhod
try:
    num1=int(input("Enter number 1 = "))
    num2=int(input("Enter number 2 = "))
    print(f"num1/num2 = {num1/num2}")
except ZeroDivisionError:
    print("cannt divide by zero, please enter proper integers")
except ValueError:
    print("Please enter proper integers")

"""iska 1st ouput:
Enter number 1 = 60
Enter number 2 = abc
Please enter proper integers

iska 2nd output: 
Enter number 1 = 50
Enter number 2 = 0
cannt divide by zero, please enter proper integers
"""

#6th method
try:
    num1=int(input("Enter number 1 = "))
    num2=int(input("Enter number 2 = "))
    print(f"num1/num2 = {num1/num2}")
except ZeroDivisionError:
    print("cannt divide by zero, please enter proper integers")
except ValueError:
    print("please enter proper integers")
except:
    print("some error occured")          #yaha par hmm some error occured isliye print kara rahe hai ki agar ZeroDivisionError aur ValueError nhi hai tho somme error occurred print karega
    