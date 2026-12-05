def add_number(x):
    x=x+1
    print(f"Inside function = {x}")
num=10
add_number(num)
print(f"outside function = {num}")

"""NOTE:-jab aap immutable objects se kamm karte ho jaise hi num mai 10 bheja wo functioncall ke paremeter mai value gaya aur operation hua....
agar num=10 jo bheje wo agar immutable objects rahta hai hto pass by value karta hai.
num ka jo value hai wo jayega uska address  nhi jayega parameter mai...
num mai jo value diye uska reference(id) alag hai aur jo parameter mai value hai uska reference(id) alag hai."""