"""
String Methods : Searching and Replacing
count(): Substring Frequency
find(): Locate First Occurance
index(): Locate (with error)
replace(): Substitue Substrings
"""
text="Puja kumari is a coder"   
print(text.count("a"))  #output:-3   kyuki a 3 baar hai
print(text.count("z"))  #output:-0   kyuki z nhi hai
print(text.count("Pu"))  #output:-1  Kyuki Pu 1 baar hai
print(text.count(" "))   #output:- 4  Kyuki 4 space hai

print(text.find("a"))  #output:- 3   kyuki a kaunsa index par hai. jo sabse pehle index par hoga wahi print karega
print(text.find("k"))  #output:- 5 Kyuki k 5th number index par hai.
print(text.find("kumari"))  #output:-5 kyuki 5 number index se code start ho rah ha
print(text.find("code"))    #output:- 17 kyuki 17 number index se code start ho rah hai
print(text.find("z"))     #output:- -1 dega kyuki z letter string mai nhi hai tho -1 print karga.... na ki error dega


#index aur find mai difference hai agar find-> mai string exits nhi karta hai thoo -1 deta hai aur index mai exits nhi karne par error deta hai.
print(text.index("a"))  #output:-3
#print(text.index("z"))  #output:-error


txt1="Puja kumari is a coder"
print(text.replace("a", "z"))     #Pujz kumzri is z coder
print(text.replace("uj", "lk"))   #Plka kumari is a coder
print(text.replace("ar", "z"))    #Puja kumzi is a coder
print(text.replace("x","z"))      #Puja kumari is a coder  # agar replace method ke under jo string exits nhi karta hai usko phir bhi error nhi deta hai.and jo hmm variable mai value dete ahi wahi print kr deta hai.and
  
