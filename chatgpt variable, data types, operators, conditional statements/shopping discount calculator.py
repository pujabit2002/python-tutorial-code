"""
Shopping Discount Calculator
Beginner to Intermediate
A shopping mall provides discounts according to the purchase amount.

Discount rules:
Purchase amount	Discount
₹5000 or above	20%
₹3000–₹4999	15%
₹1000–₹2999	10%
Below ₹1000	0%

Your tasks:
1. Take purchase amount as input.
2. Use if-elif-else.
3. Calculate discount amount.
4. Calculate final bill.
5. Print discount percentage, discount amount and final bill
"""

amount=int(input("enter the amount"))
if amount>=5000:
    discount=20
elif amount >=3000 and amount<=4999:
    discount=15
elif amount>=1000 and amount<=2999:
    discount=10
else:
    discount=0
discount_amount=amount*discount/100
final_Bill=amount-discount_amount
print(f" purchase amount: {amount}")
print(f" Discount: {discount}%")
print(f"Discount amount: {discount_amount}")
print(f"Final Bill: {final_Bill}")
