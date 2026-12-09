class password :
    stor={}
    def __init__(self,name,pass_id):
        self.name=name
        self.pass_id = pass_id

    
    def registration(self):
        password.stor[self.pass_id] = self
    @staticmethod
    def find(name):
        return password.stor.get(name)
    def login(self):
     total_attempt=3
     attempt=0
     while attempt< total_attempt:
        entrepass=input("entre password")
        if (entrepass ==self.pass_id):
           print("loginsuccessfully")
        else:
           attempt +=1
           remaining = total_attempt-attempt
           if remaining ==2:
              print("hint the password password is pass_id[:2]")
           elif remaining>0:
              print("try againg")
           else :
              print("no more attempt")
user1 = password("ayush", "ar6969")
user1.registration()
user1.find()
user1.login()
                          
        
        