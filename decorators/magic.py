class employe:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
        
    def __str__(self):
        return f"my name is {self.name}\n i am earning {self.salary} amount"
    def __len__(self):
        return len(self.name)  
    
e= employe("mai ka lal jaikisan",4940400)
print(str(e))    
print(e)
print(len(e))