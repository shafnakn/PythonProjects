# Library Management System

class Book:
    def __init__(self, title, author, isbn, quantity):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.quantity = quantity

    def display_book_details(self):
        print("\nBook Details")
        print("------------")
        print(f"Title    : {self.title}")
        print(f"Author   : {self.author}")
        print(f"ISBN     : {self.isbn}")
        print(f"Quantity : {self.quantity}")


class Author:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book_title):
        self.books.append(book_title)

    def display_author_details(self):
        print(f"\nAuthor: {self.name}")
        print("Books Written:")
        for book in self.books:
            print("-", book)


class Library:
    def __init__(self):
        self.books = []
        self.authors = {}

    # Add Book
    def add_book(self):
        try:
            title = input("Enter Book Title: ")
            author_name = input("Enter Author Name: ")
            isbn = input("Enter ISBN: ")
            quantity = int(input("Enter Quantity: "))

            book = Book(title, author_name, isbn, quantity)
            self.books.append(book)

            if author_name not in self.authors:
                self.authors[author_name] = Author(author_name)

            self.authors[author_name].add_book(title)

            print("Book added successfully!")

        except ValueError:
            print("Error: Quantity must be a number.")

    # Remove Book
    def remove_book(self):
        try:
            title = input("Enter Book Title to Remove: ")

            for book in self.books:
                if book.title.lower() == title.lower():
                    self.books.remove(book)
                    print("Book removed successfully!")
                    return

            raise Exception("Book not found.")

        except Exception as e:
            print("Error:", e)

    # Search Book
    def search_book(self):
        try:
            keyword = input("Enter Book Title or Author Name: ")

            found = False

            for book in self.books:
                if (keyword.lower() in book.title.lower() or
                        keyword.lower() in book.author.lower()):
                    book.display_book_details()
                    found = True

            if not found:
                raise Exception("No matching book found.")

        except Exception as e:
            print("Error:", e)

    # Display All Books
    def display_all_books(self):
        if not self.books:
            print("No books available in the library.")
            return

        print("\n===== All Books =====")
        for book in self.books:
            book.display_book_details()

    # Display All Authors
    def display_all_authors(self):
        if not self.authors:
            print("No authors available.")
            return

        print("\n===== All Authors =====")
        for author in self.authors.values():
            author.display_author_details()


# Main Program
def main():
    library = Library()

    while True:
        print("\n====== Library Management System ======")
        print("1. Add Book")
        print("2. Remove Book")
        print("3. Search Book")
        print("4. Display All Books")
        print("5. Display All Authors")
        print("6. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == '1':
                library.add_book()

            elif choice == '2':
                library.remove_book()

            elif choice == '3':
                library.search_book()

            elif choice == '4':
                library.display_all_books()

            elif choice == '5':
                library.display_all_authors()

            elif choice == '6':
                print("Exiting Library Management System...")
                break

            else:
                raise ValueError("Invalid choice! Please select 1-6.")

        except ValueError as e:
            print("Error:", e)


if __name__ == "__main__":
    main()