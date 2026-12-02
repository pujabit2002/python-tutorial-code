text="Programming"
#Membership operator:- in \ not in
print("P" in text)
print("p" in text)
print("z" not in text)
print("m" not in text)
print("gram" in text)
print("gorp" in text)

text1="Programming"
total=0
for ch in text1:
    if ch == "a" or ch =="e" or ch =="i" or ch =="o" or ch =="u":
        total=total+1
print(total)

text2="ProgrAmmIng"
#lengthy method
"""
total=0
for ch in text2:
    if ch=="a" or ch=="e" or ch=="i" or ch=="o" or ch=="u" or ch=="A" or ch=="E" or ch=="I" or ch=="O" or ch=="U":
        total=total+1
print(total)"""

#simple method
total=0
for ch in text2:
    if ch in "aeiouAEIOU":
        total=total+1
print(total)
