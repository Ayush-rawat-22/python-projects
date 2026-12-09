class Player:
    def __init__(self, name, coin):
        self.name = name
        self.coin = coin

    def __str__(self):
        return f"Player: {self.name}, Coins: {self.coin}"


players = {}

p1 = Player("alex", 20)
players["101"] = p1

p1.coin = 120
print(players["101"])

p2 = Player("suprem", 69)
players["102"] = p2

p2.coin = 30
print(players["102"])