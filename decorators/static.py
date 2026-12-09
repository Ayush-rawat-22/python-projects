class Employe:
    company = "hp"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def intro(self):
        intro_text = f"The name is {self.name}, the salary is {self.salary}"
        print(intro_text)

    @stasticmethod
    def sum(a,b):
      return a+b


e1 = Employe("jack", 94040)
e2 = Employe("ayush", 8405940)

# Access class attribute
print(Employe.company)

# Access company via object
print(e1.company)

# Call the correct method
e1.intro()
e2.intro()
print(sum(29,69))