def rebind(x):
    x=[100,200,300]
    print(f"inside function = {x}")
nums=[1,2,3]
rebind(nums)
print(f"outside function = {nums}")
"""
note:- jo maine nums name ka ek list diya wo chala gaya function call
ke paremerter mai aur dono ka reference bhi same hai nums list ka aur x name ka 
parameter hai but x=[100,200,300] ye hai jo (==) equal to hai wo rebind hua kyuki x== jo hmm banaye hai wo ek variable hai"""