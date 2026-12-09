class Student:

    def __init__(self, name, id):
        self.name = name
        self.id = id


class Classroom:

    def __init__(self):
        self.students = {}

    def register(self, student):
        self.students[student.id] = student

    def find(self, id):
        return self.students.get(id)


s1 = Student("ayush", 1)
s2 = Student("deepak", 11)

room1 = Classroom()
room2 = Classroom()

room1.register(s1)
room2.register(s2)

print(room1.find(1))
print(room2.find(11))