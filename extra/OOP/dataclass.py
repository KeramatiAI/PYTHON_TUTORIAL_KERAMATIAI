from dataclasses import dataclass, field

@dataclass
class Product:
    name: str
    price: float
    tags: list = field(default_factory=list)

p = Product("Book", 50000)
print(p)   # Product(name='Book', price=50000, tags=[])

"""
Output:
Product(name='Book', price=50000, tags=[])
"""