class Account:
    def __init__(self, balance):
        self.__balance = balance          # خصوصی

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance

acc = Account(1000)
# print(acc.__balance)      # ❌ AttributeError: 'Account' object has no attribute '__balance'. Did you mean: 'get_balance'?
print(acc._Account__balance) # ⚠️ دسترسی ممکن ولی نقض قرارداد

"""
Output:
1000
"""
