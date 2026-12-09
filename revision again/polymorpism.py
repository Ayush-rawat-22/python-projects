class Employee:
    def __init__(self, name, dept, salary):
        self.name = name
        self.dept = dept
        self.salary = salary

    def info(self):
        return f"{self.name} works in {self.dept} earning {self.salary}"

class Intern(Employee):
    def __init__(self, name, dept, salary, duration):
        super().__init__(name, dept, salary)
        self.duration = duration

    def info(self):  # override
        return f"{self.name} is an intern in {self.dept} for {self.duration} months earning {self.salary}"

class Manager(Employee):
    def __init__(self, name, dept, salary, team_size):
        super().__init__(name, dept, salary)
        self.team_size = team_size

    def info(self):  # override
        return f"{self.name} manages {self.team_size} people in {self.dept} earning {self.salary}"

e = Employee("Riya", "ML Engineer", 50000)
i = Intern("Ayush", "Data Analyst", 45000, 6)
m = Manager("Ravi", "Sales", 70000, 10)

print(e.info())
print(i.info())
print(m.info())
# Create mixed objects
objects = [
    Employee("Riya", "ML Engineer", 50000),
    Intern("Ayush", "Data Analyst", 45000, 6),
    Manager("Ravi", "Sales", 70000, 10)
]

# Loop through them
for obj in objects:
    print(obj.info())

