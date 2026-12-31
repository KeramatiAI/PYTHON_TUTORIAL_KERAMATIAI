class Person:

    def __init__(self,name):
        self.name = name
        print(f"Constructor class Person() -> {self.name}")

    def set_name(self,name):
        self.name = name
        print(f"name set to -> {self.name}")

    def get_name(self):
        return self.name

p = Person("davoud")

print(p.name)

p.set_name("Hasan")

print(p.get_name())

"""
Output:
Constructor class Person() -> davoud
davoud
name set to -> Hasan
Hasan
"""