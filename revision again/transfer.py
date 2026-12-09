class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return f"{self.owner} deposited {amount}. New balance: {self.balance}"

    def withdraw(self, amount):
        if amount > self.balance:
            return "Transaction failed :Insufficient funds!"
        else:
            self.balance -= amount
            return f"{self.owner} withdrew {amount}. New balance: {self.balance}"

    def get_balance(self):
        return f"{self.owner}'s balance: {self.balance}"

    def transfer(self, amount, other_account):
        if amount > self.balance:
            return "Transfer failed : Insufficient funds!"
        else:
            self.balance -= amount
            other_account.balance += amount
            return f"{self.owner} transferred {amount} to {other_account.owner}. New balance: {self.balance}"

acc=Account("point",65000)
acc2=Account("boj",5550)
print(acc.transfer(4000,acc2))
print(acc.transfer(430300,acc2))
print(acc2.get_balance())
print(acc.get_balance())