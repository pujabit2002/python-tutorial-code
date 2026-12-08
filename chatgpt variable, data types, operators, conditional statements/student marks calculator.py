"""
Student Marks Calculator
Ek student ke 5 subjects ke marks user se input lo.

Your tasks:
1. Five subjects ke marks input lo.
2. Total marks calculate karo.
3. Percentage calculate karo.
4. Average marks calculate karo.
5. Check karo student Pass hai ya Fail. Har subject mein minimum 33 marks hone chahiye.
"""
sub1=int(input("Enter the marks1"))
sub2=int(input("Enter the marks2"))
sub3=int(input("Enter the marks3"))
sub4=int(input("Enter the marks4"))
sub5=int(input("Enter the marks5"))
total=sub1+sub2+sub3+sub4+sub5
percentage=(total/500)*100
average=total/5
print(f"Total marks: {total}")
print(f"Percentage: {percentage:.1f}%")
print(f"Average: {average:.1f}")
if sub1>=33 and sub2>=33 and sub3>=33 and sub4>=33 and sub5>=33:
    print("Result: Pass")
else:
    print("Fail")