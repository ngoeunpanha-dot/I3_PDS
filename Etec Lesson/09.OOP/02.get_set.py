'''
setter = Recommend to use (no return function)
getter = Recommend to use (rturn function)
'''
class bank:
    def __init__(self):
        self.balance = 0.0

    def getBalance(self):
        return self.__balance

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if self.__balance<amount:
            print(f"Your Account No Enough Money, You Want To Withdraw {amount}$ But Your Balance Is {self.__balance}$")
        else:
            self.__balance -= amount

myAccount = bank()
myAccount.deposit(10000)
myAccount.deposit(10000)
myAccount.deposit(10000)

myAccount.withdraw(20000)
myAccount.withdraw(20000)
print(f"Balance:{myAccount.getBalance()}$")