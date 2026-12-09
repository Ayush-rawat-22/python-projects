class bank:
    def __init__(self, owner, account_no, balance=0):
        self.owner = owner
        self.balance = balance
        self.account_no = account_no

    def deposit(self, amount):
        self.balance += amount
        return f"{self.owner} deposited {amount}. New balance: {self.balance}"

    def withdraw(self, amount):
        if amount > self.balance:
            raise Exception("Insufficient funds!")

        self.balance -= amount
        return f"{self.owner} withdrew {amount}. New balance: {self.balance}"

    def transfer(self, other_account, amount):

        if amount <= 0:
            raise ValueError("Transfer amount must be positive")

        elif other_account is self:
            raise ValueError("Cannot transfer to the same account")

        elif not isinstance(other_account, bank):
            raise TypeError("Target must be a Bank account")

        self.withdraw(amount)
        other_account.deposit(amount)

        return f"{self.owner} transferred {amount} to {other_account.owner}"

    def get_balance(self):
        return f"{self.owner}'s balance: {self.balance}"


def safe_transaction(account, action, amount=0, target=None):

    try:
        if action == "deposit":
            return account.deposit(amount)

        elif action == "withdraw":
            return account.withdraw(amount)

        elif action == "balance":
            return account.get_balance()

        elif action == "transfer":

            if target is None:
                return "Transfer target required"

            return account.transfer(target, amount)

        else:
            return "Invalid action"

    except Exception as e:
        return f"Transaction failed: {e}"


accounts = {}


def register_account(account):
    accounts[account.account_no] = account


def find_account(account_number):
    return accounts.get(account_number)


ayush = bank("Ayush", "A101", 10000)
rahul = bank("Rahul", "A102", 5000)

register_account(ayush)
register_account(rahul)

print(safe_transaction(ayush, "transfer", 500, rahul))

print(ayush.get_balance())
print(rahul.get_balance())