class Meta(type):
    def __new__(mcs, name, bases, namespace):
        print(f"Construc Class {name}")
        return super().__new__(mcs, name, bases, namespace)

class MyClass(metaclass=Meta):
    pass

"""
Output:
Construc Class MyClass
"""

