#python offers methods like
#remove(), discard(), pop(), and clear() to manage set elements.
pythonfruits={"apple", "mango", "banana", "kiwi"}


#remove method ke under jo elements diye agar wo set mai nhi tho wo error print karega . key indenitation errror
pythonfruits.remove("apple")
print(pythonfruits)

#discard method hai jo agar elements exits kiya tho wo print kr dega but element exits nhi kiya tho wo phir bhi wo set  ke saare ke saare elements print karega.abs
#discard method key exits nhi karne par bhi wo erroe nhi print karta hai.
pythonfruits.discard("apple")
print(pythonfruits)
pythonfruits.discard("appleee")
print(pythonfruits)



#clear method hota hai ki delete nhi karega. but jitne bhi elements hai sab ko remove kr dega .  aur wo empty set print kr dega

pythonfruits1={"apple", "mango", "banana"}
pythonfruits1.clear()
print(pythonfruits1)


#pop method hai jo kuch bhi randomly remove kr dega.
pythonfruits2={"apple", 2, 12.4, True, "mango"}
pythonfruits2.pop()
print(pythonfruits2)
print(pythonfruits2.pop())


