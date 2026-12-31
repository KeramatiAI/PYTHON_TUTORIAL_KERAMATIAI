# Inheritance:Hierarchical
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return f"{self.name} says Hop Hop Hop"

class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow Meow Meow"

# Usage
dog = Dog("Rex")
cat = Cat("Catti")
print(dog.speak())
print(cat.speak())

"""
Output:
Rex says Hop Hop Hop
Catti says Meow Meow Meow
"""