class student :
    def __init__(self,name,id):
        self.name=name
        self.id=id
        self.assignment= {}
    def submit_assig(self,subj):
        self.assignment[subj]=True
class classroom:
    def __init__(self):
           self.students={}
           self.project=[] 
    def register(self,student):
         self.students[student.id]=student
    def find(self,id):
         return self.students.get(id)
    def add_project(self, project):
       self.project.append(project)
def check_status(self,id):

    st = self.find(id)

    for subject in self.project:

        if subject in st.assignment:
            print(subject, "submitted ")

        else:
            print(subject, "not submitted")
s1=student("joker",2)
s2=student("batman",1)
s3=student("gordan",3)
s4=student("bane",6)
a1=student("harry",1)
a3=student("ayush",22)
a2=student("suddesh",3)
room1=classroom()
room2=classroom()
room1.register(s1)
room1.register(s2)
room1.register(s3)
room1.register(s4)
a=[a1,a2,a3]
for i in a :
    room2.register(i)
projects = ["power bi", "python", "gotham"]

for p in projects:
    room1.add_project(p)
s1.submit_assig("python")
s1.submit_assig("power bi")

s2.submit_assig("gotham")

s3.submit_assig("python")

a1.submit_assig("excel")
a1.submit_assig("sql")

a3.submit_assig("python")
print(check_status(room1,2))