class Student:
    def __init__(self, name, dept, salary):
        self.name = name
        self.dept = dept
        self.salary = salary

    def info(self):
        return f"{self.name} works in {self.dept} earning {self.salary}"

    def __str__(self):
        return f"{self.name} ({self.dept}) - {self.salary}"

s=Student("ayush","data analyst",45000)
print(s)
print(s.info())