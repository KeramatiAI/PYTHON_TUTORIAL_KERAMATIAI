class Point:
    __slots__ = ("x", "y")
    def __init__(self, x, y):
        self.x, self.y = x, y

p = Point(1, 2)

print(p)
"""
Output:
<__main__.Point object at 0x0000027012F8E2F0>
"""
# p.z = 3    # ❌ AttributeError

"""
Output:
<__main__.Point object at 0x0000027012F8E2F0>
Traceback (most recent call last):
  File "C:\Users\Annonymous\PycharmProjects\PYTHON_TUTORIAL_KERAMATIAI\extra\OOP\__slots.py", line 9, in <module>
    p.z = 3    # ❌ AttributeError
    ^^^
AttributeError: 'Point' object has no attribute 'z'
"""