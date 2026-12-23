#agar ek particular error ko point karna hai example ValueError kowo bhi likh skate hai
try:
    num=int("hello") 
except ValueError as e :
    print(f"Caught an error: {e}")
    print(f"Error type: {type(e).__name__}")

"""
agar ValueError diye hai tho sirf ValueError ko lega    but   agar aise likhte (except Exception as e) tho wo apne hisab se deta error message
iska output:
Caught an error: invalid literal for int() with base 10: 'hello'
Error type: ValueError
"""