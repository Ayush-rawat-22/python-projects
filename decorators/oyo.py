class Animal:
    location = "australia"

    def __init__(self, name):
        self.name = name

    def speak(self):
        print("generic animal")


class Dog(Animal):
    def speak(self):
        print("woof")
        super().speak()   # Call Animal.speak()


d = Dog("bruno")
d.speak()

print(d.location)