"""
Write a Python program to calculate Simple Interest.

Requirements:
1. Take principal amount from the user.
2. Take rate of interest from the user.
3. Take time in years from the user.
4. Calculate Simple Interest.
5. Calculate Total Amount.
"""
principal=int(input("Enter the pricipal amount"))
rate=int(input("Enter the rate of interest"))
time=int(input("Enter the time"))
simple_interest=principal*rate*time/100
total_amount=principal*(1+rate*time/100)
#total_amount=principal+simple_interest     #hmm aise bhi total amount calculate kr sakte hai
print(f"simple interest: {simple_interest:.1f}")
print(f"Total Amount: {total_amount}")