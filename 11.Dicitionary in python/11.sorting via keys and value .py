marks={"math":45, "science":92, "english":90, "hindi":78}
ans=sorted(marks.items(), key=lambda x:x[1])
#print(ans)
print(dict(ans))

#example: iske upar abala question ka
marks=[("math",85), ("science",92), ("english",60), ("hindi",78)]
print(dict(marks))


marks1={"math":45, "science":92, "english":90, "hindi":78}
ans=sorted(marks1.items(), key=lambda x:x[0])
print(ans)
print(dict(ans))