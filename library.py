from abc_shop.library_management.book import Book
from abc_shop.library_management.member import Member

class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    # Add Book
    def add_book(self):
        book_id = int(input("Enter book id: "))
        title = input("Enter book title: ")
        author = input("Enter book author: ")
        quantity = int(input("Enter book quantity: "))
        self.books[book_id] = Book(book_id, title, author, quantity)
        print("Book added successfully!")

    # Remove Book
    def remove_book(self):
        book_id = int(input("Enter book id to remove: "))
        if book_id in self.books:
            del self.books[book_id]
            print("Book removed successfully!")
        else:
            print("Book not found!")

    # View Books
    def view_books(self):
        if not self.books:
            print("No books available.")
            return
        print("\nBooks List:")
        for book in self.books.values():
            print(f"ID:{book.book_id}, Title:{book.title}, Author:{book.author}, Qty:{book.quantity}")

    # Search Book
    def search_book(self):
        book_id = int(input("Enter book id to search: "))
        if book_id in self.books:
            book = self.books[book_id]
            print(f"Found: {book.title} by {book.author}")
        else:
            print("Book not found")

    # Add Member
    def add_member(self):
        member_id = int(input("Enter member id: "))
        name = input("Enter member name: ")
        self.members[member_id] = Member(member_id, name)
        print("Member added successfully!")

    # View Members
    def view_members(self):
        if not self.members:
            print("No members found.")
            return
        for member in self.members.values():
            print(f"ID:{member.member_id}, Name:{member.name}")

    # Borrow Book
    def borrow_book(self):
        member_id = int(input("Enter member id: "))
        book_id = int(input("Enter book id: "))

        if member_id in self.members and book_id in self.books:
            book = self.books[book_id]
            if book.quantity > 0:
                self.members[member_id].borrowed_books.append(book_id)
                book.quantity -= 1
                print("Book borrowed successfully!")
            else:
                print("Book out of stock!")
        else:
            print("Invalid member or book ID")

    # Return Book
    def return_book(self):
        member_id = int(input("Enter member id: "))
        book_id = int(input("Enter book id: "))

        if member_id in self.members:
            if book_id in self.members[member_id].borrowed_books:
                self.members[member_id].borrowed_books.remove(book_id)
                self.books[book_id].quantity += 1
                print("Book returned successfully!")
            else:
                print("This book was not borrowed")
        else:
            print("Invalid member ID")

    def view_stock(self):
        for book in self.books.values():
            print(f"{book.book_id}\t{book.title}\t\t{book.author}\t\t{book.quantity}")