""" Agar set mai hmko access karna hai tho usko membership operator use karte hai kyuki 
hmm set no indexing use karte hai."""

#1st question
fruits={"apple", "Mango", "banana"}
print("apple" in fruits)
print("grapes" in fruits)
print("Kiwi" not in fruits)


#2nd question
allowed_users={"rahul", "priya", "Karan"}
user=input("Enter username:")
if user in allowed_users:
    print("Access granted.")
else:
    print("Access denied.")