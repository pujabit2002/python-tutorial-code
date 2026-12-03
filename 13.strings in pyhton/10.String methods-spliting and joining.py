"""
String Methods: Splitting and Joining
split(): Break string into List
join(): combine List into String
"""
text="Puja kumari is a coder"
#
#Note:- print(list(text))agar hmm aise likhte hai tho iska output hoga har ek letter ko string mai kr dega.
print(list(text))     #output:-['P', 'u', 'j', 'a', ' ', 'k', 'u', 'm', 'a', 'r', 'i', ' ', 'i', 's', ' ', 'a', ' ', 'c', 'o', 'd', 'e', 'r']

#split method hai jo ek ek letter ko list mai deta hai .
print (text.split())    #output:-['Puja', 'kumari', 'is', 'a', 'coder']

print(text.split("a"))      #output:-['Puj', ' kum', 'ri is ', ' coder']
print(len(text.split()))   #output:-5


#join:- combine list to string
my_list=["p","u","j","a","k","u","m","a","r","i"]
print(str(my_list))    # output:-['p', 'u', 'j', 'a', 'k', 'u', 'm', 'a', 'r', 'i']

#agar hme join karna hai tho uske liye join method use karte hai
print("".join(my_list))     #output:-pujakumari
print(type("".join(my_list)))       #output:-<class 'str'>
#2nd method
ans="".join(i for i in my_list)
print(ans)             #output:-pujakumari
print(type(ans))        #output:-<class 'str'>
#hmm jisko bhi joining karne bale usko hmm string rakhe total elemnt. ex:-

"""
my_list1=["p","u","j","a",5]
ans="".join(my_list1)
print(ans)  output:- ye error print karega kyuki list mai ek value int hai."""


my_list2=["p","u","j","a","k","u","m","a","r","i",5,3,244.33,"python","coder"]
ans="-".join(str(ch) for ch in my_list2)
print(ans)      #output:-p-u-j-a-k-u-m-a-r-i-5-3-244.33-python-coder
print(type(ans))     #output:-<class 'str'>