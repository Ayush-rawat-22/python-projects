class student :
    def __init__(self,name,roll_no,section):
        self.name=name
        self.roll_no=roll_no
        self.section=section
    students={}
    def registration(self):
        student.students[self.roll_no]=self
    def find(roll_no):
        if roll_no not in student.students:
            raise Exception ("roll_no dont exist")
        
        return student.students[roll_no]

s1 = student("Ayush",101,"A")
s2 = student("Rahul",102,"B")
s1.registration()
s2.registration()
x = student.find(101)
print(x) 


