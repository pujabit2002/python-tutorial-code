# Bulit in functions ka jitna bhi method hai sab ke sab ASCII code par atttach hai.

text="pujakumari"
print(len(text))    #10
print(min(text))    #a

txt="PujaKumari"
print(min(txt))     #K
print(min(txt), ord(min(txt)))   #K 75
print(ord("a"))     #aise karne ASCII Code milta hai.

print(max(txt), ord(max(txt)))   #u 117


#string can contain digits and letters
txt1="Pujakum(#@JKHKIdhaari0"
print(min(txt1),ord(min(txt1)))
print(max(txt1),ord(max(txt1)))
print(sorted(txt1))