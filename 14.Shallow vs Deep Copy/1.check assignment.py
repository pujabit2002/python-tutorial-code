original=[1,2,3]
copy=original
copy.append(100)
print(copy)             #output:-[1, 2, 3, 100]
print(original)         #output:-[1, 2, 3, 100]
#mUtable objects mai agar hmm aopy karte hai tho wo copy nhi hote hai... uska reference copy hota hai.
xyz=copy
abc=xyz
print(xyz)
print(abc)