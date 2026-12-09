class employe:
    company = "accenture hyderabad"
    def __init__(self,name,department,salary):
        self.name=name
        self.department=department
        self.salary=salary
class manager(employe):
    def __init__(self,name,department,salary,team):
        super().__init__(name,department,salary)
        self.team=team
    def __str__(self):
        return (f"{self.name} role {self.department} team {self.team} salary{self.salary}")

class interm(employe):
    def __init__(self, name, department, salary,duration):
        super().__init__(name, department, salary)
        self.duration=duration
    def __str__(self):
        return (f"i am {self.name} an intern {self.department} in {self.company}")

h=manager("priya","manager",59500,"marketing")
print(h)
i=interm("ayush rawat","data analyst",45000,"4")
print(i)