class Book:

    def __init__(self, name, book_id):
        self.name = name
        self.book_id = book_id
        self.borrowed = False

    def borrow(self):

        if self.borrowed:
            raise Exception("Book not available")

        self.borrowed = True

        return "Book issued successfully"


books = {}

def register(book):
    books[book.book_id] = book


def find(book_id):
    return books.get(book_id)


python_book = Book("Python", "A101")

register(python_book)

b = find("A101")

print(b.name)

print(b.borrow())

print(b.borrow())   # Raises Exception