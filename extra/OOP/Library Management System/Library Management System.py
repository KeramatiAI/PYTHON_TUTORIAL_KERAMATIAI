from abc import ABC, abstractmethod

class LibraryItem(ABC):
    count = 0                          # مشخصه کلاس

    def __init__(self, title, year):
        self.title = title
        self.year = year
        self._available = True
        LibraryItem.count += 1

    @abstractmethod
    def info(self):
        pass

    def borrow(self):
        if not self._available:
            raise RuntimeError("در دسترس نیست")
        self._available = False

    def return_item(self):
        self._available = True

    @property
    def available(self):
        return self._available

    def __repr__(self):
        return f"{type(self).__name__}({self.title!r}, {self.year})"


class Book(LibraryItem):
    def __init__(self, title, year, author):
        super().__init__(title, year)
        self.author = author

    def info(self):
        return f"کتاب «{self.title}» نوشته {self.author} ({self.year})"


class Magazine(LibraryItem):
    def __init__(self, title, year, issue):
        super().__init__(title, year)
        self.issue = issue

    def info(self):
        return f"مجله «{self.title}» شماره {self.issue} ({self.year})"


# استفاده
items = [
    Book("بوف کور", 1937, "صادق هدایت"),
    Magazine("دانشمند", 2024, 42),
]

for item in items:
    print(item.info())

items[0].borrow()
print(items[0].available)   # False
print(f"تعداد آیتم‌ها: {LibraryItem.count}")   # 2

"""
Output:
System.py" 
کتاب «بوف کور» نوشته صادق هدایت (1937)
مجله «دانشمند» شماره 42 (2024)
False
تعداد آیتم‌ها: 2
"""