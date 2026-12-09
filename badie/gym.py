class gym:
    def __init__(self,name,member_id,status):
        self.name=name
        self.member_id=member_id
        self.status=status
    member={}
    def registration(self):
        gym.member[self.member_id] = self
    def find(member_id):
        return gym.member.get(member_id) 
    def check_in(self):

     if self.status:
        return "Entry allowed"

     return "Entry not allowed"
    def __str__(self):
     return f"{self.name} and {self.member_id}"
a=gym("krish","69a",True)
b=gym("ayush","44b",True)
c=gym("lalit yamal","69c",False)

s=[a,b,c]
for obj in s:
   obj.registration()

m=gym.find("69a")
print(m)
print(a.check_in())
print(b.check_in())