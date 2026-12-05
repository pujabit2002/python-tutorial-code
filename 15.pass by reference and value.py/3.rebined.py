def rebind(x):
    x=[100,200,300]
    print(f"inside function = {x}")
nums=[1,2,3]
rebind(nums)
print(f"outside function = {nums}")