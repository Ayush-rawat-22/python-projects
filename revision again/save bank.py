class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return f"{self.owner} deposited {amount}. New balance: {self.balance}"

    def withdraw(self, amount):
        if amount > self.balance:
            raise Exception("Insufficient funds!")
        self.balance -= amount
        return f"{self.owner} withdrew {amount}. New balance: {self.balance}"

    def get_balance(self):
        return f"{self.owner}'s balance: {self.balance}"


def safe_transaction(account, action, amount=0):
    try:
        if action == "deposit":
            return account.deposit(amount)
        elif action == "withdraw":
            return account.withdraw(amount)
        elif action == "balance":
            return account.get_balance()
        else:
            return "Invalid action!"
    except Exception as e:
        return f"Transaction failed :{e}"


# Example usage
acc = Account("Ayush", 100)
print(safe_transaction(acc, "deposit", 50))
print(safe_transaction(acc, "withdraw", 200))  # This will fail
print(safe_transaction(acc, "balance"))
