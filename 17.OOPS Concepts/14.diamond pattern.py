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
d.hello()