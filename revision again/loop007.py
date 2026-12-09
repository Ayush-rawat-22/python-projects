class movie:
    def __init__(self,name,gener,id):
        self.name=name
        self.gener=gener
        self.id=id
class user:
    def __init__(self,name,id):
        self.name=name
        self.id=id
        self.watched={}
    def watched_movie(self,movie):
        self.watched[movie.id]=movie
class netflixe:
    def __init__(self):
       self.users={}
       self.movies=[]
    def register(self,user):
        self.users[user.id]=user
    def find(self,id):
        return self.users.get(id)
    def add_movie(self,film):
        self.movies.append(film)
m1 = movie("Batman","Action",1)
u1 = user("Ayush",101)
u1.watched_movie(m1)