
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
shallow[4][1]=999
shallow[6]=1000
print(original)
print(shallow)