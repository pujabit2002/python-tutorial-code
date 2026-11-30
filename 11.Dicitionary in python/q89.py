"""
Q89. Top 3 Subjects by Marks
Given a dictionary of subjects and their marks, sort it by marks in descending 
order. Then, print only the top 3 subjects with the highest marks.

"""
subjects={
    "Mathematics":88,
    "Science":95,
    "English":72,
    "History":80,
    "Geography":67,
    "Computer":91,
}
#1st method
ans = sorted(subjects.items(), key= lambda x:x[1], reverse=True)
print(ans[0:3])

#2nd method
ans=sorted(subjects.items(), key= lambda x:x[1], reverse=True)
result=ans[0:3]
print(result)


#3rd method
#for details in result: use karne se output ka value tuple mai print karega
ans=sorted(subjects.items(), key =lambda x:x[1], reverse = True)
result=ans[0:3]
for details in result:
    #print(details)
    print(f"sub={details[0]} , marks={details[1]}")


#4th method
for sub, mark in result:
    print(f"sub={sub},marks={mark}")