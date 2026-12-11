class Distance:
    def __init__(self,km):
        self.km=km
d1=Distance(10)
d2=Distance(5)
#hmm koi 2 object ko direct add nhi kr sakte hai... aise hmm nhi likh sakte hai print(d1+d2)
# hmm aise likhge print(d1.km+d2.km)
print(d1.km+d2.km)