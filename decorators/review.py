class Employe:
    company = "nvidia"

    def __init__(self, name):
        self.name = name

    def intro(self):   # must include self
        intro = f"I am {self.name}"
        print(intro)

    @staticmethod
    def sum(a, b):
        print(a + b)

    @classmethod
    def change(cls, new_company):
        cls.company = new_company


e1 = Employe("james bond")
e2 = Employe("batman")

# Call the method correctly
e1.intro()
e2.intro()

# Call static method correctly
Employe.sum(39, 4874404)

# Access class attribute
print(Employe.company)

# Change class attribute using classmethod
Employe.change("open ai")
print(Employe.company)
