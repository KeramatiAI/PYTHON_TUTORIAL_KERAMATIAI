# Inheritance:Hierarchical
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        print(f"Constructor->Employee(),{self.name},{self.salary}")

    def display_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size
        print(f"Constructor->Manager(),{self.name},{self.salary},{self.team_size}")

    def display_details(self):
        return f"{super().display_details()}, Team Size: {self.team_size}"

class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language
        print(f"Constructor->Developer(),{self.name},{self.salary},{self.programming_language}")

    def display_details(self):
        return f"{super().display_details()}, Language: {self.programming_language}"

# Usage
manager = Manager("David", 80000, 10)
developer = Developer("Jessy", 60000, "Python")
print(manager.display_details())
print(developer.display_details())

"""
Output:
Constructor->Employee(),David,80000
Constructor->Manager(),David,80000,10
Constructor->Employee(),Jessy,60000
Constructor->Developer(),Jessy,60000,Python
Name: David, Salary: 80000, Team Size: 10
Name: Jessy, Salary: 60000, Language: Python
"""