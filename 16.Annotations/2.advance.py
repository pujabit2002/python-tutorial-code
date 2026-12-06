"""def max_marks(marks:list[int])-> int:
    return max(marks)
ans=max_marks([65,32,67,87,33])
print(ans)"""

#2nd method:---- older version
from typing import List
def max_marks(marks:List[int])->int:
    return max(marks)
ans=max_marks([66,87,54,89,42,80])
print(ans)



def print_list(lst:list[int|str]):
    print(lst)
print_list([65,4,323,33,"gff","dff"])


