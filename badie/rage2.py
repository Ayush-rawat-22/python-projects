class player :
    players={}
    def __init__(self,name,id,coin):
        self.name=name
        self.id=id
        self.coin=coin
    def register(self):
        player.players[self.id] = self
    def find(id):
        return player.players.get(id)
    def add(self,more_coin):
        self.coin +=more_coin
        return f" {more_coin} is added to {self.name} and now coins are {self.coin}" 
    def deduct(self,more_coin):
        if more_coin > self.coin :
            return "action  cant be performed"
        self.coin -=more_coin
        return  f" {more_coin} is deducted to {self.name} and now coins are {self.coin}"
p1=player("alex","p101",20)
p1.register()
p2=player("sam","p102",30)
p2.register()
p1.add(10)
p2.deduct(2) 