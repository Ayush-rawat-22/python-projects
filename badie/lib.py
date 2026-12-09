class lib():
    book={}
    def __init__(self,title,id,status):
        self.title=title
        self.id=id
        self.status=status
    def register(self):
        lib.book[self.id]=self
    @staticmethod
    def find(id):
        return lib.book.get(id)
    def issued(self):
        if self.status :
            return ("book is available")
        return ("book is issued")
    def return_book(self):
     if self.status:
        return "This book was not issued"

     self.status = True
     return "Book returned successfully"
a=lib("the secret","b101",True)
b=lib("subconcious","b102",False)
s=[a,b]
for item in s:
    item.register
print(lib.find("b101"))
print(a.issued())
print(b.issued())
print(b.return_book())
print(a.return_book())