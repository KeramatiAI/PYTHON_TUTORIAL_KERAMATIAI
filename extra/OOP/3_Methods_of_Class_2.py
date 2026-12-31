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
    def class_method(cls,s=str):
        hair_c,eye_c,skin_c,h,w,blood_t = s.split(",")
        print(f"class method")
        return cls(hair_c.strip(),eye_c.strip(),skin_c.strip(),h.strip(),w.strip(),blood_t.strip())

    # static methods
    @staticmethod
    def static_method():
        print(f"static method")

p = Person("Black","Brown","Cream",180.75,80.25,"O+")

p.instance_method()
person_2 = Person.class_method("Blue,Yellow,Black,165.75,76.25,O-")
print(person_2.hair_color)
print(person_2.eye_color)
print(person_2.skin_color)
print(person_2.height)
print(person_2.weight)
print(person_2.blood_type)

"""
Output:
an instance of class Person() created , Black,Brown,Cream,180.75,80.25,O+
instance method
class method
an instance of class Person() created , Blue,Yellow,Black,165.75,76.25,O-
Blue
Yellow
Black
165.75
76.25
O-
"""