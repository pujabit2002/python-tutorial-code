text="Programming"
#1st method
n=len(text)
for i in range(0,n):
    print(text[i])
#2nd method
for char in text:
    print(char)

text1="Programming"
#1st method
total=0
n=len(text)
for i in range(0,n):
    if text[i]=="o" or text[i]=="O":
        total=total+1
print(total)



"""
Using a while loop:-
For more control, you can use a while loop with an index:
"""
name = "Python"
i = 0
while i < len(name):
    print(name[i])
    i += 1




"""
Using enumerate()
When you need both the character and its index simultaneously:
"""
for index, char in enumerate(text):
    print(f"ind = {index} and ch = {char}")


#agar hmm (text,start=5) likhte hai tho first index 5 se start hoga.
for index, char in enumerate(text,start=5):
    print(f"ind = {index} and ch = {char}")


"""
Practical Application: Count Vowels
Here’s how you can count vowels in a sentence using a for loop:
"""
sentence="Welcome to Python Programming"
vowels="aeiouAEIOU"
count=0
for char in sentence:
    if char in vowels:
        count=count+1
print(f"Total vowels: {count}")