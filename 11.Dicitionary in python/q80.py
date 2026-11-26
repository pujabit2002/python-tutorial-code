"""
Q80: Safe Subject Access (HW)
Define a dictionary with five subjects and their respective marks.
Utilize the get() method to try accessing a subject that is not in the
dictionary, ensuring it prints "Not Available" as a defaul
"""
marks={"phy":99, "bio":97,"che":95,"sst":92,"hindi":90}
subject="bio"
ans=marks.get(subject)
if ans is None:
    print("subject not found")
else:
    print(f"marks={ans}")