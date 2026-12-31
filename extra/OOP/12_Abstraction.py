from abc import ABC, abstractmethod

class Payment(ABC):                 # کلاس انتزاعی
    @abstractmethod
    def pay(self, amount):
        pass

    @abstractmethod
    def refund(self, amount):
        pass

class CreditCard(Payment):
    def pay(self, amount):
        return f"پرداخت {amount} با کارت"
    def refund(self, amount):
        return f"بازگشت {amount} به کارت"

# p = Payment()   # ❌ TypeError: نمی‌توان از کلاس انتزاعی نمونه ساخت
