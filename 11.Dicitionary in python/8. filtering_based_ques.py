marks={"maths":89, "phy":56, "che":89,"eng":45, "hindi":67}
for subject, score in marks.items():
    if score >=80:
        print(f"{subject}: Excellent")
    elif score>=60:
        print(f"{subject}:Good")
    else:
        print(f"{subject}: Needs Improvement")
