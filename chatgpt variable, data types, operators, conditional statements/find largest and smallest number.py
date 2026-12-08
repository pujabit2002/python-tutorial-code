num1=int(input("Enter the first number"))
num2=int(input("Enter the second number"))
num3=int(input("Enter the third number"))
if num1==num2 and num2==num3:
    print("All three numbers are equal")
else:
    #find largest number
    if num1>=num2:
        if num1>=num3:
            largest=num1
        else:
            largest=num3
    else:
        if num2>=num3:
            largest=num2
        else:
            largest=num3
    #find smallest value
    if num1<=num2:
        if num1<=num3:
            smallest=num1
        else:
            smallest=num3
    else:
        if num2<=num3:
            smallest=num2
        else:
            smallest=num3
    print(f"largest number: {largest}")
    print(f"smallest number: {smallest}")