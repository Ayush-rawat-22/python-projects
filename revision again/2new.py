class bank :
    def __init__(self,name,id,balance=0):
        self.name=name
        self.id=id
        self.balance=balance
    def deposite(self,amount):
        self.balance += amount
        return f"{amount} is added in {self.name} bank {self.id}"
    def withdraw(self,amount):
        if amount > self.balance :
            raise Exception ("insufficent balance")
        self.balance -=amount
    def transfer(self,other_account,amount):
        if amount<0 :
            raise ValueError ("invalide amount")
        elif other_account is self :
            raise ValueError ("undefine account")
        elif not isinstance(other_account,bank):
            raise ValueError ("target must be value error")

        self.withdraw(amount)
        other_account.deposite(amount)
        return f"transfer has completed {amount} has transfer from {self.name} to {other_account.name}"

    def safe_transfer(self,action,amount,target=0):
      try :
        if action == "deposite" :
            return self.deposite(amount)
        elif action == "withdraw" :
            return self.withdraw(amount)
        elif action == "transfer":
            if target is None :
                return "target is required "
            return self.transfer(target,amount)
        return "invalide"
      except Exception as e :
          return "transation failed "
accounts={}
def register_account(account):
    accounts[account.id] = account
def find(id):
    return accounts.get(id)
ayush = bank("Ayush", "A101", 10000)
rahul = bank("Rahul", "A102", 5000)

register_account(ayush)
register_account(rahul)

print(ayush.safe_transfer("transfer", 500, rahul))

print(ayush.balance)
print(rahul.balance)
