"""
-> upper(): Converts all characters in the string to uppercase.
-> lower(): Converts all characters in the string to lowercase.
-> title(): Converts the first character of each word to uppercase and the remaining to lowercase.
-> capitalize(): Converts only the first character of the entire string to uppercase and the rest to lowercase.
-> swapcase(): Swaps the case of each character – uppercase becomes lowercase and vice versa.
"""
text="Puja kumari is a codera#@!$^* JH8345342.,;[]'a#3#"


""" 
text.upper()
print(text)
agar aise hmm likhte hai tho wo upper case or method kaam nhi karega kyuki string immutable hota hai. 
tho sabse pehle usko ek variable mai assign kr lege aur uske baad print karege
"""
ans=text.upper()
print(ans)     #PUJA KUMARI IS A CODERA#@!$^* JH8345342.,;[]'A#3#
print(text)      #Puja kumari is a codera#@!$^* JH8345342.,;[]'a#3#
print(text.upper())      #PUJA KUMARI IS A CODERA#@!$^* JH8345342.,;[]'A#3#
print(text.lower())     #puja kumari is a codera#@!$^* jh8345342.,;[]'a#3#
print(text.title())    #Puja Kumari Is A Codera#@!$^* Jh8345342.,;[]'A#3#
#capitalize hai jo san sentence ka first letter capital karta hai.
print(text.capitalize())    #Puja Kumari Is A Codera#@!$^* Jh8345342.,;[]'A#3#
print(text.swapcase())    #pUJA KUMARI IS A CODERA#@!$^* jh8345342.,;[]'A#3#
