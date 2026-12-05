def mutate(x):
    x[0]=100
    x.append(100)
    print(f"inside function = {x}")
nums=[1,2,3]
mutate(nums)
print(f"outside function = {nums}")

#note:- mutate = agar aap uss adress ke under change kr rahe ho usko mutating kahte hai.x[0]=100 matalab ki uske under change kr rae hai ya appen