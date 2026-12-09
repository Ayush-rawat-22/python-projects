class account :
    def __init__(self,name,id,balance=0):
        self.name=name
        self.id=id
        self.balance=balance
    def deposite(self,amount):
        self.balance +=amount
        return f"amount {amount}  in {self.id} "
    def withdraw(self,amount):
        if amount > self.balance :
            return "invalide action"
        elif amount <=0 :
           return " invalide amount "
        self.balance -=amount
        return f"{amount} is withdraw from {self.id} bank"
alex = account("Alex", "A101", 500)
print(alex.deposite(1000))  
