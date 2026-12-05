"""
CHECKING CONTENT(T/F)
isalpha(): All Letters?
isdigit(): All Digits?
isalnum(): AlphaNumeric Only?
isspace(): All whitespacae(\n,\t) and space?
startswith() and endswith()
"""
text="Puja Kumari"
print(text.isalpha())   #ye False print karna kyuki ek sapce diye hai.
txt="pujakumari"
print(txt.isalpha())    #ye True print karega kyuki yaha par isrf letter hai

txt1="PujaKumari$%@##"
if txt1 .isalpha():
    print("Yes the name is good")
else:
    print("No name is not good")

txt2="PujaKumari$%@##"
print(txt2.isdigit())    #False

txt3="87432568632"
print(txt3.isdigit())   #True
txt4="1334.88"
print(txt4.isdigit())    #False


txt5="jg57567"
print(txt5.isalnum())     # True    #isalnum() matlab alpha aur numeric dono hona chahiye.

txt6="hfhefe 5455"
print(txt6.isalnum())   #False

txt7="   "
print(txt7.isspace())   #True    # only spaces

txt8="    \n\t"
print(txt8)

txt9="Puja Kumari"
print(txt9.startswith("P"))    #True     
print(txt9.startswith("Pp"))       #False
print(txt9.startswith("Puj"))       #True
print(txt9.endswith("ari"))     #True
print(txt9.endswith("Dssds"))   #False


age=input("Enter age")
if age.isdigit():
    if int(age)>=18:
        print("You can vote")
    else:
        print("you can not vote")
else:
    print("please enter proper age")