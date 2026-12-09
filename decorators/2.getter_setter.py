class Employe:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def first(self):   # method inside class
        l = self.name.split(" ")
        print(l)
        return l[0]


e = Employe("jack sparrow", 20000)
e.project = 6
print(e.project)
print(e.name, e.salary, e.project)
print(e.first())   # call method on object
