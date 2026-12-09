class student :
    students={}
    def __init__(self,name,id):
        self.name=name
        self.id=id
        self.courses=[]
    def register(self):
        student.students[self.id]=self
    @staticmethod
    def find(id):
        return student.students.get(id)

    def enrolment(self, course):
     if course in self.courses:
        return "Already enrolled in this course"

     self.courses.append(course)
     return f"Successfully enrolled in {course}"
    def drop(self, course):
     if course not in self.courses:
        return "You are not enrolled in this course"

     self.courses.remove(course)
     return f"Successfully dropped {course}"

a = student("Aarav", "S101")
b= student("aarna","s102")
c=student("anvi","s103")
l=[a,b,c]
for item in l :
   item.register()
print(student.find("s102"))
print(b.enrolment("mathsdata"))

print(a.enrolment("Python"))
print(a.enrolment("Python"))
print(a.enrolment("Math"))
print(a.drop("Python"))

