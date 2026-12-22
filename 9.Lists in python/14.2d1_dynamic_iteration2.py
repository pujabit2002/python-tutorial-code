matrix=[
    [5, 7, 2, 3, 1],
    [6, 3, 8, 1, 3],
    [6, 4, 9, 0, 2],
    [3, 6, 3, 8, 1],
]
rows=len(matrix)
columns=len(matrix[0])
for i in range(0,rows):
    for j in range(0, columns):
        print(matrix[i][j], end=" ")
    print()

#chatgpt example
matrix=[
    [3,9,2],
    [4,3,9,78,5],
    [9,8,3,2,6,8]
]
rows=len(matrix)
new_list=[]
for i in range(0,rows):
    column=len(matrix[i])
    for j in range(0,column):
        new_list.append(matrix[i][j])
print(new_list)


total=0
for x in range(0,rows):
    column= len(matrix[i])
    for y in range(0,column):
        total=total+matrix[i][j]
print(total)
