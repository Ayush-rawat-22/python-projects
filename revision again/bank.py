class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return f"{self.owner} deposited {amount}. New balance: {self.balance}"

    def withdraw(self, amount):
        if amount > self.balance:
            # Case 1: Not enough money
            return f"Transaction failed : Insufficient funds!"
        else:
            # Case 2: Enough money, proceed
            self.balance -= amount
            return f"{self.owner} withdrew {amount}. New balance: {self.balance}"

    def get_balance(self):
        return f"{self.owner}'s balance: {self.balance}"


# Example usage
acc = Account("Ayush", 100)

print(acc.deposit(50))      # Works fine
print(acc.withdraw(30))     # Enough balance → goes to else branch
print(acc.withdraw(200))    # Not enough balance → goes to if branch
print(acc.get_balance())    # Still runs after failed withdrawal

