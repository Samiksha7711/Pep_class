class LibraryItem:
    def __init__(self, book_name, borrow_days):
        self.book_name = book_name
        self.borrow_days = borrow_days

    def charge(self):
        pass


class Book(LibraryItem):
    def charge(self):
        return self.borrow_days * 10


class Magazine(LibraryItem):
    def charge(self):
        return self.borrow_days * 10


class LibraryApp:
    def __init__(self, item):
        self.item = item

    def details(self):
        print("Item Type:", type(self.item).__name__)
        print("Borrow Days:", self.item.borrow_days)
        print("Borrowing Charge:", self.item.charge())




obj = Book("Python Book", 5)
app1 = LibraryApp(obj)
app1.details()

print()

s = Magazine("Science Today", 3)
app2 = LibraryApp(s)
app2.details()
