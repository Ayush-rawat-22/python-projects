class bankaccount:
    acc = {}

    def __init__(self, owner, account_id, balance=0):
        self.owner = owner
        self.account_id = account_id
        self.balance = balance
        self.transcation = []

    def register(self):
        bankaccount.acc[self.account_id] = self

    @staticmethod
    def find(account_id):
        return bankaccount.acc.get(account_id)

    def deposite(self, amount):
        if amount <= 0:
            return "Amount must be positive"

        self.balance += amount
        self.transcation.append(f"Deposited {amount}")
        return f"Deposited {amount}. Balance: {self.balance}"

    def withdraw(self, amount):
        if amount <= 0:
            return "Amount must be positive"

        if amount > self.balance:
            return "Insufficient balance"

        self.balance -= amount
        self.transcation.append(f"Withdrew {amount}")
        return f"Withdrew {amount}. Balance: {self.balance}"

    def transfer(self, amount, other_account):
        if amount <= 0:
            return "Amount must be positive"

        if amount > self.balance:
            return "Insufficient balance"

        if other_account is self:
            return "Cannot transfer to the same account"

        self.balance -= amount
        other_account.balance += amount

        self.transcation.append(
            f"Transferred {amount} to {other_account.account_id}"
        )
        other_account.transcation.append(
            f"Received {amount} from {self.account_id}"
        )

        return f"Transferred {amount} successfully"

    def history(self):
        return self.transcation

a = bankaccount("Aarav", "A101", 1000)
b = bankaccount("Mira", "A102", 500)

a.register()
b.register()

print(a.deposite(200))
print(a.withdraw(300))
print(a.transfer(100, b))

print(a.history())
print(b.history())