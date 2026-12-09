class Employee:
    def __init__(self, name, dept, salary):
        self.name = name
        self.dept = dept
        self.salary = salary
class Intern(Employee):
    def __init__(self, name, dept, salary, duration):
        super().__init__(name, dept, salary)  # parent sets name, dept, salary
        self.duration = duration              # child adds duration
    def __str__(self):
        return (f"{self.name} pro by {self.duration}-{self.salary}")
i=Intern("ar","cr",494020204,500)
print(i)    


        