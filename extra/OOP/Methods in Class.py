class MathUtils:
    pi = 3.14

    def instance_method(self):
        return f"نمونه، pi={self.pi}"

    @classmethod
    def class_method(cls):
        return f"کلاس {cls.__name__}، pi={cls.pi}"

    @staticmethod
    def add(a, b):
        return a + b

m = MathUtils()
print(m.instance_method())      # ✅
print(MathUtils.class_method()) # ✅
print(MathUtils.add(2, 3))      # ✅

"""
Output:
نمونه، pi=3.14
کلاس MathUtils، pi=3.14
5
"""