# Inheritance:Single
class Animal:                    # (Parent Class)
    def __init__(self, name):
        self.name = name
        print(f"constructor:Animal() , {self.name}")

    def speak(self):
        return "It produces a sound."

class Dog(Animal):               # (Child Class)
    def __init__(self, name, breed):
        super().__init__(name)   # فراخوانی __init__ والد
        self.breed = breed
        print(f"constructor:Dog() , {self.name}")

    def speak(self):
        return super().speak() + "Hop Hop Hop"


d = Dog("rex","breeed")
print(d.speak())

