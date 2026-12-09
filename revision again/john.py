class employe :
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def first(self):
        l=self.name.split(" ")
        print(l)
        return l[0]
    def setname(self,one):
        l=self.name.split(" ")
        newname= f"{one} {l[1]}"
        self.name=newname

e= employe("john prime",48349)
print(e.name)
e.first()
print(e.first())
e.setname("jony")
print(e.setname)
print(e.name)