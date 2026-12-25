"""ValueError
#print(int("abc"))
output:- 
Traceback (most recent call last):
  File "d:\MTech2027-29\python-tutorial-code\18.exception handling\2.2.basics.py", line 2, in <module>
    print(int("abc"))
          ^^^^^^^^^^
ValueError: invalid literal for int() with base 10: 'abc'  
PS D:\MTech2027-29\python-tutorial-code> 
"""


"""TypeError
#print("5"+5)
output:-
Traceback (most recent call last):
  File "d:\MTech2027-29\python-tutorial-code\18.exception handling\2.2.basics.py", line 5, in <module>
    print("5"+5)
          ~~~^~
TypeError: can only concatenate str (not "int") to str 
"""

"""ZeroDivisionError
#print(10/0)
output:
Traceback (most recent call last):
  File "d:\MTech2027-29\python-tutorial-code\18.exception handling\2.2.basics.py", line 25, in <module>
    print(10/0)
          ~~^~
ZeroDivisionError: division by zero
"""

"""IndexError
fruits=["apple", "banana"]
print(fruits[5])
output:
Traceback (most recent call last):
  File "d:\MTech2027-29\python-tutorial-code\18.exception handling\2.2.basics.py", line 35, in <module>
    print(fruits[5])
          ~~~~~~^^^
IndexError: list index out of range"""

"""KeyError
data ={"name":"Kumod"}
print(data["age"])
output:
Traceback (most recent call last):
  File "d:\MTech2027-29\python-tutorial-code\18.exception handling\2.2.basics.py", line 45, in <module>
    print(data["age"])
          ~~~~^^^^^^^
KeyError: 'age'
"""



"""
text="hello"
print(text.append("!"))
output:-
Traceback (most recent call last):
  File "d:\MTech2027-29\python-tutorial-code\18.exception handling\2.2.basics.py", line 55, in <module>
    print(text.append("!"))
          ^^^^^^^^^^^
AttributeError: 'str' object has no attribute 'append' 
"""