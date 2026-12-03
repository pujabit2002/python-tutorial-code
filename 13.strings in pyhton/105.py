"""
Q105: Palindrome Check
Write a function is_palindrome(text) that returns True if the given 
string is a palindrome (ignoring case and spaces).
"""

def is_pallindrone(text:str):
    text=text.lower().replace(" ","")
    return text == text[::-1]


print(is_pallindrone("rececar"))
print(is_pallindrone("Never odd or even"))
print(is_pallindrone("hello"))