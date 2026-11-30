#1st questiion
#Normal way
squares={}
for i in range(1,11):
    squares[i]=i*i
print(squares)

# Dictionary comprehension
squares={i:i*i for i in range(1,11)}
print(squares)


#2nd question
marks={"math":85, "science":92, "hindi":45}
#Keep only subjects where marks>80
top={sub: m for sub, m in marks.items() if m>80}
print(top)

#Transform - double all marks
doubled={sub: m*2 for sub, m in marks.items()}
print(doubled)

#creating a dict from two lists
subjects=["math", "Science", "english"]
scores=[85,92,78]
result={s:sc for s, sc in zip(subjects, scores)}
print(result)

