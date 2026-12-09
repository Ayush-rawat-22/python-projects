prices = {
    "apple": 30,
    "banana": 20,
    "eggs": 10,
    "milk": 35,
    "chocolate": 10,
    "snikers chocolate": 30,
    "coffe": 50,
}
class Cart:
    def __init__(self, name):
        self.name = name
        self.items = []
    def add(self,item):
        self.items.append(item)
        return f"product {item} has been added to cart"
    def remove(self,item):
        if item in self.items :
        
          self.items.remove(item)
          return f"product {item} has been removed to cart"
        return "product dont exist in cart"
    def total(self):
        total_price=0
        for item in self.items :
            total_price += prices[item]
        return f"total bill is {total_price} "
    def __str__(self):
     return f"{self.name}'s cart: {self.items}, total bill: {self.total()}"
# 1. Create three separate carts
alice = Cart("Alice")
bob = Cart("Bob")
charlie = Cart("Charlie")

# 2. Store products in each cart
alice.add("apple")
alice.add("milk")
alice.add("apple")

bob.add("banana")
bob.add("eggs")

charlie.add("coffe")
charlie.add("chocolate")

# 3. Store all cart objects in one list
carts = [alice, bob, charlie]

# 4. Print every cart and its bill
for cart in carts:
    print(cart)