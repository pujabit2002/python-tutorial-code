"""
Slicing Strings
Slicing is a powerful technique that allows you to extract a specific portion or "slice" from a string. It works similarly to how you slice lists in Python, using a 
start, stop, and optional step index
"""
text="Programmimg"
print(text[0:4])   #Prog
print(text[4:10])   #rammim
print(text[:6])    #Progra
print(text[6:])    #mmimg
print(text[:])   #Programmimg
print(text[10:5:-1])   #gmimm
print(text[7::-1])     #mmargorP
#Reverse a string
print(text[::-1])     #gmimmargorP
print(text[1:8:2])    #rgam