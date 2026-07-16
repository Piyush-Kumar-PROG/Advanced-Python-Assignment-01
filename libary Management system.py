class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_borrowed = False

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"ID: {self.book_id}, Title: {self.title}, Author: {self.author}, Status: {status}"


class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book):
        self.borrowed_books.append(book)

    def return_book(self, book):
        self.borrowed_books.remove(book)


class Library:
    def __init__(self):
        self.books = {}
        self.students = {}

    def add_book(self, book):
        self.books[book.book_id] = book
        print(f"Book '{book.title}' added successfully.")

    def register_student(self, student):
        self.students[student.student_id] = student
        print(f"Student '{student.name}' registered successfully.")

    def borrow_book(self, student_id, book_id):
        if student_id not in self.students:
            print("Student not found.")
            return

        if book_id not in self.books:
            print("Book not found.")
            return

        student = self.students[student_id]
        book = self.books[book_id]

        if book.is_borrowed:
            print("Book is already borrowed.")
        else:
            book.is_borrowed = True
            student.borrow_book(book)
            print(f"{student.name} borrowed '{book.title}'.")

    def return_book(self, student_id, book_id):
        if student_id not in self.students or book_id not in self.books:
            print("Invalid Student ID or Book ID.")
            return

        student = self.students[student_id]
        book = self.books[book_id]

        if book in student.borrowed_books:
            book.is_borrowed = False
            student.return_book(book)
            print(f"{student.name} returned '{book.title}'.")
        else:
            print("This book was not borrowed by this student.")

    def display_books(self):
        print("\nLibrary Books:")
        for book in self.books.values():
            print(book)


# ---------------- Main Program ----------------

library = Library()

# Add 2 books
book1 = Book(101, "Python Programming", "Guido van Rossum")
book2 = Book(102, "Data Structures", "Mark Allen Weiss")

library.add_book(book1)
library.add_book(book2)

# Register 2 patrons (students)
student1 = Student(1, "Piyush")
student2 = Student(2, "Omkar")

library.register_student(student1)
library.register_student(student2)

# Display available books
library.display_books()

# Borrow books
library.borrow_book(1, 101)   # Alice borrows Python Programming
library.borrow_book(2, 102)   # Bob borrows Data Structures

# Display books after borrowing
library.display_books()

# Return one book
library.return_book(1, 101)

# Display books after returning
library.display_books()
             

                    
