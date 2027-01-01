class Animal:                    # کلاس والد (Base)
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "It Produce a sound"

class Dog(Animal):
    def speak(self):
        return f"{self.name}, Hop Hop Hop"

class Cat(Animal):
    def speak(self):
        return f"{self.name}, Meww Meww Meww"

d = Dog("Rex")
print(isinstance(d, Dog))      # True
print(isinstance(d, Animal))   # True

"""
Output:
True
True
"""