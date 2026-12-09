class Student:

    def __init__(self,name):
        self.name = name

class Classroom:

    def __init__(self):
        self.students = {}

    def register(self,student):
        self.students[student.name] = student

    def find(self,name):
        return self.students.get(name)

s1 = Student("Ayush")

room = Classroom()

room.register(s1)

x = room.find("Ayush")

print(x.name)