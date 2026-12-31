class Person:

    def __init__(self,name):
        self.name = name
        print(f"Constructor class Person() -> {self.name}")

    @property
    def person(self):
        return self.person
    @person.setter
    def person(self,value):
        self.name = value



p = Person("davoud")

print(p.name)

p.name = "Ally" # Setter
print(p.name)   # Getter

"""
Output:
Constructor class Person() -> davoud
davoud
Ally
"""