from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass
class Card(Payment):
    def pay(self, amount):
        return f"Paid {amount} using Card "

class UPI(Payment):
    def pay(self, amount):
        return f"Paid {amount} using UPI "

class Cash(Payment):
    def pay(self, amount):
        return f"Paid {amount} using Cash "
c = Card()
u = UPI()
ca = Cash()
payments = [c, u, ca]
for p in payments:
    print(p.pay(500))
