class Person:

    # class attributes
    type = "Human"

    def __init__(self,hair_color,eye_color,skin_color,height,weight,blood_type):
        # instance attributes
        self.hair_color = hair_color
        self.eye_color = eye_color
        self.skin_color = skin_color
        self.height = height
        self.weight = weight
        self.blood_type = blood_type
        print(f"an instance of class Person() created , "
              f"{self.hair_color},"
              f"{self.eye_color},"
              f"{self.skin_color},"
              f"{self.height},"
              f"{self.weight},"
              f"{self.blood_type}")
    # Methods of Class(instance methods/class methods/static methods)

    # instance methods
    def instance_method(self):
        print(f"instance method")

    # class methods
    @classmethod
    def class_method(cls):
        print(f"class method")

    # static methods
    @staticmethod
    def static_method():
        print(f"static method")

p = Person("Black","Brown","Cream",180.75,80.25,"O+")

p.instance_method()
p.class_method()
p.static_method()