
"""
#2nd method shallow copy
import copy
original=[1,2,3]
shallow=copy.copy(original)
print(id(original))     #output:-2598158799232
print(id(shallow))      #output:-2598158801152
shallow.append(100)
print(original)         #output:-[1, 2, 3]
print(shallow)         #output:-[1, 2, 3, 100]"""

import copy
original=[23,123,43,675,[212,24,654,122],33,54,232]
shallow=copy.copy(original)
print(id(original))
print(id(shallow))
#agar hmm list ke under list mai(nested list) index ke value ko change karte hai tho wo original mai bhi change hoga aur copy mai bhi jsie ki output mai dekh sakte hai.
shallow[4][1]=999      #output:-[23, 123, 43, 675, [212, 999, 654, 122], 33, 54, 232]
#agar list mai change karte hai tho list ke under jo list hai usme value change nhi hooga.
shallow[6]=1000        #output:-[23, 123, 43, 675, [212, 999, 654, 122], 33, 1000, 232]
print(original)
print(shallow)



#NOTE:- agar nested list mai(list ke under jo list hai) usko sirf change hai tho deep copy use karege... deep copy use karne se original ka value change nhi hoga.

