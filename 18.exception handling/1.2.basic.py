#try:- matalb ki agar hmm try ke under jaise hi gaye uske under age mai hmm 18 de ya 18 se jayada de ya 18 ke equal de usko hisab se wo output print kr dega but....abs
# agar hmm int ke alawa kuch bhi age mai dete the wo ValueError deta tha aur code ko wahi par stop kr deta hai.abs
# agar ValueError nhi chahiye tho usko except ke under dekar print mai kuch de dege

try:
    age=int(input("Enter age: "))
    if age>=18:
        print("Adult")
    else:
        print("Not Adult")
except:
    print("Some error occured")
# yaha par agar hmm age mai int dete hai tab tho wo sahi output dete hai jaise aap niche dekh sakte hai
"""
output:-
Enter age: 12 
Not Adult
2nd output:-
Enter age: 34
Adult
""" 

# yaha hai agar hmm age mai int ke alawa kuch dete hai tho error(ValueError) nhi dekar wo some error occured print kr dega
"""
output:-
Enter age: kipu
Some error occured
""" 