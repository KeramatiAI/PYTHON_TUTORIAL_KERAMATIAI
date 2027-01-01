from enum import Enum

class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3

print(Color.RED.name, Color.RED.value)   # RED 1

"""
Output:
RED 1
"""