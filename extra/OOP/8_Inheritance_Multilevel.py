# Inheritance:Multilevel
class A:
    def __init__(self,name):
        self.name = name

    def method_a(self):
        print("method_a->A()")

class B(A):
    def __init__(self,name):
        self.name = name
        print("Constructor B()")

    def method_b(self):
        print("method_b->B()")

class C(B):
    def __init__(self,name):
        self.name = name
        print("Constructor C()")

    def method_c(self):
        print("method_c->C()")

class D(C):
    def __init__(self, name):
        self.name = name
        print("Constructor D()")

d = D("object d")

d.method_a()
d.method_b()
d.method_c()

"""
Output:
Constructor D()
method_a->A()
method_b->B()
method_c->C()
"""