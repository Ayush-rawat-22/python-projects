class student :
    def __init__(self,name,id,section):
        self.name=name 
        self.id=id
        self.section=section
class classroom :
    def __init__(self):
        self.students={}
    def register(self,student):
        self.students[student.id] = student.name
    def find(self,id):
        return self.students.get(id)
s1=student("ayush",1,"c")
s2=student("pushplata",2,"c")
s3=student("batman",7,"b")
room1=classroom()
room2=classroom()
room1.register(s1)
room1.register(s2)
room2.register(s3)
print(room1.find(1))
print(room2.find(s3))
print(room1.find(s2))

