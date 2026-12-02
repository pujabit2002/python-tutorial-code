"""
Indexing Strings
Every character in a string has a specific position, known as an index. This allows you to access individual characters or parts of a string. Python uses two 
types of indexing:
"""
"""
Positive Indexing (Left to Right)
Indexes start from 0 for the first character and increase by one for each subsequent character towards the right.
"""
name="Python"
print(name[0])   #P
print(name[3])   #h
print(name[5])   #n


"""
Negative Indexing (Right to Left)
Indexes start from -1 for the last character and decrease as you move towards the left.
"""
name="Python"
print(name[-1])      #n
print(name[-3])      #h
print(name[-6])      #P


"""
This allows for convenient access to characters from either end of the string. For example, to get the first and last character of a word:
"""
word=input("Enter a word")
print(f"First character:{word[0]}")
print(f"last character:{word[-1]}")


"""
Watch Out: Accessing an index that doesn't exist will raise an IndexError. If a string has 6 characters, valid positive indices are 0 to 5, and valid 
negative indices are -1 to -6.
"""