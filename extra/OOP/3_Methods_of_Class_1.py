class Car:
    # class attribute (مشترک بین همه نمونه‌ها)
    wheels = 4

    def __init__(self, color, brand):
        # instance attributes
        self.color = color
        self.brand = brand
        print(f"instance created -> color: {self.color} , brand: {self.brand}")

    def start(self):                      # instance method
        return f"ماشین {self.color} روشن شد"

    @classmethod
    def from_string(cls, s):              # class method: از رشته شیء می‌سازد
        color, brand = s.split(",")
        return cls(color.strip(), brand.strip())

    @staticmethod
    def is_valid_color(c):                # static method: به cls/self نیازی ندارد
        return c in ["red", "blue"]


# --- ساخت با constructor معمولی ---
my_car = Car("red", "barez")
print(my_car)                 # <__main__.Car object at ...>
print(my_car.wheels)          # 4
print(my_car.color)           # red
print(my_car.brand)           # barez
print(my_car.start())         # ماشین red روشن شد

# --- ساخت با classmethod (از رشته) ---
my_car_2 = Car.from_string("Blue, Yazd")
print(my_car_2.color, my_car_2.brand) # Blue Yazd
print(my_car_2.start())           # ماشین Blue روشن شد

# --- static method ---
print(Car.is_valid_color("red"))    # True
print(Car.is_valid_color("green"))  # False

"""
Output:
instance created -> color: red , brand: barez
<__main__.Car object at 0x00000230CF494D40>
4
red
barez
ماشین red روشن شد
instance created -> color: Blue , brand: Yazd
Blue Yazd
ماشین Blue روشن شد
True
False
"""