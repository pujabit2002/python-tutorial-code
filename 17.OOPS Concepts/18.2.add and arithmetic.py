class Distance:
    def __init__(self,km):
        self.km=km
    def __add__(self,other):
        return Distance(self.km+other.km)  #agar isi ko aapko ek object chahiye tho .. abhi mere ko 15 value de raha hai integer de raha hai na 10+5 ek integer de raha hai but mai chahta hu ki ye ek distance hi de de tho ek aur new object bana dege Distance(return self.km+other.km) ye likhege aur agar iske badd run karege tho ek address dega
d1=Distance(10)
d2=Distance(5)
print(d1+d2)   #output<__main__.Distance object at 0x00000202C1915E80