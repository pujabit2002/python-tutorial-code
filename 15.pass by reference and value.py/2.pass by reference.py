"""def add_item(x):
    x.append(100)
    print(f"Inside function = {x}")
nums=[1,2,3]
add_item(nums)
print(f"outside function = {nums}")"""
"""
Note:-maine tho sirf inside bale function mai 100 kiya tho bahar bala outside function mai bhi 100 kaise add hua hai ..
jab aap ek mutable object karte hai tho wo kya hota hia ki pass by reference(address) hota hai ...
jaise hi maine nums=[1,2,3] parameter mai bheje tho uska nums ka value nhi gaya upar ... nume ka reference(address) hi chala gaya.
"""




import copy
def add_item(x):
    x=copy.deepcopy(x)
    x.append(100)
    print(f"Inside function = {x}")
nums=[1,2,3]
add_item(nums)
print(f"outside function = {nums}")
#agar sirf inside function mai change karna hai tho deep cop use krkke sakte hai.