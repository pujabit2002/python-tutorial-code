"""
These methods are crucial for data cleaning, allowing you to remove unwanted whitespace or specified characters from the beginning, end, or both sides of a 
string. This ensures data consistency and prevents errors in comparisons
"""

"""
strip()
: Remove Leading/Trailing
Removes all whitespace characters (spaces, tabs, newlines) from both ends of the string. The original string remains unchanged.
"""
pythontext="    Hello world    "
print(pythontext.strip())   #output:-Hello world

"""
lstrip()
: Remove Leading
Removes all whitespace characters from the left (leading) end of the string. Useful for left-justifying text or cleaning data entry.
"""
pythontext1="    hello world    "
print(pythontext1.lstrip())     #output:-hello world

"""
rstrip()
: Remove Trailing
Removes all whitespace characters from the right (trailing) end of the string. Ideal for removing trailing newlines from file reads or right-justified text.
"""
pythontext2="    Hello world    "
print(pythontext2.rstrip())     #output:-    Hello world


#QUESTION:-
text="###important###"
print(text.lstrip("#"))     #output:-important###
print(text.rstrip("#"))     #output:-###important
print(text.strip("#"))      #output:-important
