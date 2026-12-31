class Person:
  def __init__(self, name, family):
    self.name = name # Public property
    self.family = family # Public property

p1 = Person("Linus", "Torvalds")
print(p1.name)
print(p1.family)

"""
Output:
Linus
Torvalds
"""