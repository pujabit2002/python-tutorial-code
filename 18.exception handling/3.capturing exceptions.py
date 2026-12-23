#ZeroDivisionError
#ValueError
"""
try:
    num1=int(input("Enter number 1 = "))
    num2=int(input("Enter number 2 = "))
    print(f"num1/num2 = {num1/num2}")
except:
    print("some error occured")"""

"""output:
iska 1st output:
Enter number 1 = 10
Enter number 2 = 2
num1/num2 = 5.0

iska 2nd output:
Enter number 1 = 10
Enter number 2 = 0
some error occured

iska 3rd output:
Enter number 1 = 10
Enter number 2 = kupu
some error occured"""


#ab yaha par hmm 0(zero) se divide bhi kr rahe hai tho some error occured de raha hai aur agar hmm input mai string bhi de rahe hai tho some error occured deraha hai .... iske liye hmm capturing exceptions padhte hai.a
"""
try:
    num1=int(input("Enter number 1 = "))
    num2=int(input("Enter number 2 = "))
    print(f"num1/num2 = {num1/num2}")
except Exception as e:
    print("some error occured")
    print (e)"""

"""
iska 1st output:
Enter number 1 = 10
Enter number 2 = 0
some error occured
division by zero

iska 2nd output:-
Enter number 1 = 10
Enter number 2 = 2
num1/num2 = 5.0

iska 3rd output:
Enter number 1 = 10
Enter number 2 = kupu
some error occured
invalid literal for int() with base 10: 'kupu'
"""

# APNA NOTE:-jo hmm print(e) diyehai usko mai message aa raha hai 
"""
try:
    num1=int(input("Enter number 1 = "))
    num2=int(input("Enter number 2 = "))
    print(f"num1/num2 = {num1/num2}")
except Exception as e:
    print(f"error message = {e}")
"""

"""
iska 1st output:
Enter number 1 = 10
Enter number 2 = 0
error message = division by zero

iska 2nd output:
Enter number 1 = 10
Enter number 2 = 2
num1/num2 = 5.0

iska 3rd output:
Enter number 1 = 1kupu
error message = invalid literal for int() with base 10: '1kupu'
"""

#ab hmmko ye karna hai ki ZeroDivisionError and ValueError name bhi bata do
try:
    num1=int(input("Enter number 1 = "))
    num2=int(input("Enter number 2 = "))
    print(f"num1/num2 = {num1/num2}")
except Exception as e:
    print(type(e).__name__)             #Note:  .__name__  ek bulit in function bss isko yaad kr lo
    print(f"Error message = {e}")

"""
iska 1st output:
Enter number 1 = 10
Enter number 2 = 0
ZeroDivisionError
Error message = division by zero

iska 2nd output:
Enter number 1 = 10
Enter number 2 = 2
num1/num2 = 5.0

iska 3rd output:
Enter number 1 = 10
Enter number 2 = kupu
ValueError
Error message = invalid literal for int() with base 10: 'kupu'
"""


#Example
l=[1,2,3]
print(type(l).__name__)
#output:  list