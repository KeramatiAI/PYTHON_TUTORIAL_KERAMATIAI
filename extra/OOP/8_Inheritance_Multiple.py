class A:
    def __init__(self,name):
        self.name = name
    def speak(self):
        return "Speak->A()"

class B:
    def __init__(self,name):
        self.name = name
        print("Constructor B()")

    def sleep(self):
        print("Sleep->B()")

class C:
    def __init__(self,name):
        self.name = name
        print("Constructor C()")

    def sport(self):
        print("Sport->C()")

class D(A,B,C):
    def __init__(self, name):
        self.name = name
        print("Constructor D()")

d = D("object d")

d.speak()
d.sleep()
d.sport()