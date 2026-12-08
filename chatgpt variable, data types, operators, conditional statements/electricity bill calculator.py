"""
Electricity Bill Calculator
Numerical Coding
 Beginner–Intermediate


An electricity company charges customers according to their electricity consumption.

Electricity rates:
Units consumed	Price per unit
0–100	₹5
101–200	₹7
201–300	₹10
Above 300	₹12

Your tasks:
1. Take electricity units as input.
2. Use if-elif-else to select the rate.
3. Calculate the total electricity bill.
4. Print units, rate per unit and total bill.
"""

electricity_units=int(input("Enter the electricity units"))
if electricity_units>=0 and electricity_units<=100:
    rate_per_unit=5
elif electricity_units>=101 and electricity_units<=200:
    rate_per_unit=7
elif electricity_units>=201 and electricity_units<=300:
    rate_per_unit=10
else:
    rate_per_unit=12
total_bill= electricity_units*rate_per_unit
print(f"Electricity units : {electricity_units}")
print(f"Rate per unit = {rate_per_unit}")
print(f"total bill : {total_bill}")