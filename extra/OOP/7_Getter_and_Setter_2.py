class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("زیر صفر مطلق ممکن نیست")
        self._celsius = value

t = Temperature(25)
t.celsius = 30        # setter اجرا می‌شود
print(t.celsius)      # getter اجرا می‌شود → 30

"""
Output:
30
"""