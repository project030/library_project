

class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.__year = year

    def get_year(self):
        return self.__year

    def set_year(self, y):
        if str(y).isdigit():
            self.__year = y
        else:
            print("Invalid year")

    def show(self):
        print(f"| {self.title} | {self.author} | {self.__year} |")


class BorrowedBook(Book):
    def __init__(self, title, author, year, borrower):
        super().__init__(title, author, year)
        self.borrower = borrower
        self.__due_date = "2025-06-01"

    def get_due(self):
        return self.__due_date

    def set_due(self, date):
        if "-" in date:
            self.__due_date = date
        else:
            print("Format: YYYY-MM-DD")

    def show(self):
        super().show()
        print(f"  >> {self.borrower} | {self.__due_date}")


books = []
borrowed = []


FILE_PATH = r"data.txt"


def save_data():
    f = open(FILE_PATH, "w")
    for b in books:
        f.write(f"BOOK,{b.title},{b.author},{b.get_year()}\n")
    for b in borrowed:
        f.write(f"BORROWED,{b.title},{b.author},{b.get_year()},{b.borrower},{b.get_due()}\n")
    f.close()


def load_data():
    try:
        f = open(FILE_PATH, "r")
        for line in f:
            line = line.strip()
            if line == "":
                continue
            parts = line.split(",")
            if parts[0] == "BOOK":
                books.append(Book(parts[1], parts[2], parts[3]))
            elif parts[0] == "BORROWED":
                bb = BorrowedBook(parts[1], parts[2], parts[3], parts[4])
                bb.set_due(parts[5])
                borrowed.append(bb)
        f.close()
    except:
        pass


def add_book():
    title = input("Title: ")
    if title == "": print("Empty!"); return
    author = input("Author: ")
    if author == "": print("Empty!"); return
    year = input("Year: ")
    if not year.isdigit(): print("Numbers only"); return
    books.append(Book(title, author, year))
    save_data()
    print("✓ Added")


def delete_book():
    if not books: print("No books"); return
    title = input("Title: ")
    for b in books:
        if b.title.lower() == title.lower():
            books.remove(b)
            save_data()
            print("✓ Deleted")
            return
    print("Not found")


def update_book():
    title = input("Title: ")
    for b in books:
        if b.title.lower() == title.lower():
            a = input(f"Author ({b.author}): ")
            if a: b.author = a
            y = input(f"Year ({b.get_year()}): ")
            if y: b.set_year(y)
            save_data()
            print("✓ Updated")
            return
    print("Not found")


def view_books():
    if not books: print("No books"); return
    print("--- Books ---")
    for b in books: b.show()


def borrow_book():
    title = input("Title: ")
    for b in books:
        if b.title.lower() == title.lower():
            name = input("Borrower: ")
            if not name: print("Empty!"); return
            bb = BorrowedBook(b.title, b.author, b.get_year(), name)
            bb.set_due(input("Return date (YYYY-MM-DD): "))
            borrowed.append(bb)
            books.remove(b)
            save_data()
            print("✓ Borrowed")
            return
    print("Not found")


def view_borrowed():
    if not borrowed: print("No borrowed books"); return
    print("--- Borrowed ---")
    for b in borrowed: b.show()


def return_book():
    title = input("Title: ")
    for b in borrowed:
        if b.title.lower() == title.lower():
            books.append(Book(b.title, b.author, b.get_year()))
            borrowed.remove(b)
            save_data()
            print("✓ Returned")
            return
    print("Not found")


load_data()

while True:
    print("\n=== Library ===")
    print("1.Add  2.Delete  3.Update  4.View")
    print("5.Borrow  6.View Borrowed  7.Return  8.Exit")
    choice = input("> ")

    if choice == "1": add_book()
    elif choice == "2": delete_book()
    elif choice == "3": update_book()
    elif choice == "4": view_books()
    elif choice == "5": borrow_book()
    elif choice == "6": view_borrowed()
    elif choice == "7": return_book()
    elif choice == "8": print("Bye!"); break
    else: print("?")
