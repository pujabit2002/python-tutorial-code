#MRO:- Method Resolution Order
class A:
    def hello(self):
        print("A")
class B(A):
    def hello(self):
        print("B")
class C(A):
    def hello(self):
        print("C")
class D(B,C):
    pass
d=D()
d.hello()      #output:-B
print(D.__mro__)       #output:-(<class '__main__.D'>, <class '__main__.B'>, <class '__main__.C'>, <class '__main__.A'>, <class 'object'>) 