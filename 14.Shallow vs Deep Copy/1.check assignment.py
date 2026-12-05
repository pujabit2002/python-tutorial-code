original=[1,2,3]
copy=original
copy.append(100)
print(copy)             #output:-[1, 2, 3, 100]
print(original)         #output:-[1, 2, 3, 100]
#mUtable objects mai agar hmm aopy karte hai tho wo copy nhi hote hai... uska reference copy hota hai.
xyz=copy
abc=xyz
print(xyz)              #output:-[1, 2, 3, 100]
print(abc)             #output:-[1, 2, 3, 100]
#agar interview proof mange de tho usko hmm id print krke dege
print(id(copy))
print(id(copy))
print(id(xyz))
print(id(abc))

#agar address change hai tho hmm kisi mai bhi change karege sab mai change hoga.\
print(original is copy) #is hai jo address check karta hai
print(original== copy) #==hai jo value check karta hai

