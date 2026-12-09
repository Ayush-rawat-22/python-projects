class Employee:
    company = "HP"   # class attribute

    def __init__(self, name, salary):#A class method is a method that receives the class itself (cls) as the first argument instead of the object (self).

#t’s defined using the @classmethod decorator.

#ou use it when the method needs to work with class-level data (like class attributes) rather than individual object data.
        self.name = name
        self.salary = salary

    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company   # modifies class attribute for all objects

# Before change
print(Employee.company)   # HP

# Change company using class method
Employee.change_company("Microsoft")

# After change
print(Employee.company)   # Microsoft
