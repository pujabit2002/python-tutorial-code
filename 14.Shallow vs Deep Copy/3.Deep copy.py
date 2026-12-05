import copy
original=[12,33,54,33,[223,3,245,6654,22],233,5454,3334,322]
shallow=copy.deepcopy(original)
print(id(original)) #output:-3188029987072
print(id(shallow))  #output:-3188032992192
shallow[4][1]=9999
shallow[6]=10000
print(original)   #output:-[12, 33, 54, 33, [223, 3, 245, 6654, 22], 233, 5454, 3334, 322] 
print(shallow)   #output:-[12, 33, 54, 33, [223, 9999, 245, 6654, 22], 233, 10000, 3334, 322]

#NOTE:- agar nested list mai(list ke under jo list hai) usko sirf change hai tho deep copy use karege... deep copy use karne se original ka value change nhi hoga.
