class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # Private property

p1 = Person("Davoud", 39)
print(p1.name)
print(p1.__age)  # This will cause an error

# Davoud
# Traceback (most recent call last):
#   File "C:\Users\Annonymous\PycharmProjects\PYTHON_TUTORIAL_KERAMATIAI\extra\OOP\6_Encapsulation.py", line 8, in <module>
#     print(p1.__age)  # This will cause an error
#           ^^^^^^^^
# AttributeError: 'Person' object has no attribute '__age'