original=[1,2,3]
shallow=original.copy()
print(id(original))   # original ka id alag hai
print(id(shallow))       #copy kaa id alag hai
shallow.append(100)
print(original)       #output[1,2,3]
print(shallow)            #output:-[1, 2, 3, 100]