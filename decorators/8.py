class Person:
    def __init__(self, age):
        self.age = age

    @staticmethod
    def is_adult(age):
        return age >= 18

print(Person.is_adult(16))  # Output: False
print(Person.is_adult(21))  # Output: True
