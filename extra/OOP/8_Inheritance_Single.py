class Animal:
    def __init__(self,name):
        self.name = name
    def speak(self):
        return "Animal Speak"

    def sleep(self):
        print("Sleep->Animal")

class Dog(Animal):
    def __init__(self,name):
        self.name = name
        print("Constructor Dog()")

    def speak(self):
        return f"{self.name} Speak , Hop Hop Hop"

class Cat(Animal):
    def __init__(self,name):
        self.name = name
        print("Constructor Cat()")

    def speak(self):
        return f"{self.name} speak , Mew Mew Mew"

d = Dog("REX")
c =Cat("Catti")

d.speak()
c.speak()

d.sleep()
c.sleep()

"""
Output:
Constructor Dog()
Constructor Cat()
Sleep->Animal
Sleep->Animal
"""