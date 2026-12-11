class A:
    def hello(self):
        print("Hello from A")
class B:
    def hello(self):
        print("Hello from B")
class C:
    def hello(self):
        print("Hello from C")
class D(B,C):
    pass
d=D()
d.hello()             #Hello from B.....kyuki jab hmm class D banaye tho usme hmm do diye B,C kkrke tho wo sabse pehle priority Pehle(B) bala ko dega.