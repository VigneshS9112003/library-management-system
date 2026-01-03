from abc_shop.library_management.library import Library


class Main:
    def __init__(self):
        self.library = Library()

    def menu(self):
        while True:
            print("1. Add book")
            print("2. Remove book")
            print("3. Show books")
            print("4. Search books")
            print("5. Add member")
            print("6. View member")
            print("7. Borrow book")
            print("8. Return book")
            print("9. View stock")
            print("10. Exit")
            choice = int(input("Enter your choice: "))
            if choice == 1:
                self.library.add_book()
            elif choice == 2:
                self.library.remove_book()
            elif choice == 3:
                self.library.view_books()
            elif choice == 4:
                self.library.search_book()
            elif choice == 5:
                self.library.add_member()
            elif choice == 6:
                self.library.view_members()
            elif choice == 7:
                self.library.borrow_book()
            elif choice == 8:
                self.library.return_book()
            elif choice == 9:
                self.library.view_stock()
            elif choice == 10:
                print("Thank you")
                break
            else:
                print("Invalid choice")

system = Main()
system.menu()