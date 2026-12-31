class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __str__(self):            # نمایش رشته‌ای برای کاربر
        return f"({self.x}, {self.y})"

    def __repr__(self):           # نمایش رسمی برای توسعه‌دهنده
        return f"Point({self.x}, {self.y})"

    def __add__(self, other):     # عملگر +
        return Point(self.x + other.x, self.y + other.y)

    def __eq__(self, other):      # عملگر ==
        return self.x == other.x and self.y == other.y

    def __len__(self):            # تابع len()
        return 2


p = Point(10,20)
other = Point(100,200)
print(p.__str__())
print(p.__repr__())
print(p.__add__(other))
print(p.__eq__(other))
print(p.__len__())

"""
Output:
(10, 20)
Point(10, 20)
(110, 220)
False
2
"""
