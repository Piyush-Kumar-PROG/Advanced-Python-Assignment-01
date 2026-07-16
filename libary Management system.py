class book:
    def __init__(self,book_id,title,author):
        self.book_id= book_id
        self.title= title
        self.author= author
        self.is_borrorwed = False
    def __str__(self):
        status = "Borrorwed" if self.is_borrorwed else "avaiable"
        return f"ID: {self.book_id}, Title: {self.title}, Author: {self.author}, Status: {status}"
    
class student:
    def __init__(self,student_id, name):
        self.student_id= student_id
        self.name= name
        self.borrrowed_books = []
    def borrowed_books(self,book):
        self.borrrowed_books.append(book)
    def return_book(self,book):
        self.borrowed_books.remove(book)
        
class library:
    def __init__(self):
        self.books = {}
        self.student = {}
        
    def add_book(self,book):
        self.books[book.book_id] = book
        print(f"Book '{book.title}' added successfully.")
        
    def register_student(self,student):
        self.student[student.student_id] = student
        print(f"Student '{student.name}' registered successfully.")
        
    def borrow_book(self,student_id, book_id):
        if student_id not in self.students:
            print("Student not Found.")
            return
        if book_id not in self.books:
            print("book not found")
            return
        book = self.books[book_id]
        student = self.students[student_id]
        if book.is_borrowed:
            print("book is already borrowed")
        else:
            book.is_borrowed = True
            student.borrow_book(book)
            print(f"{student.name} borrowed '{book.title}'.")
            
    def return_book(self,student_id,book_id):
         if student_id not in self.students or book_id not in self.books:
             print("invalid Student Id or Book ID.")
             return
         book = self.books[book_id]
         student = self.student[student_id]
         if book in student.borrowed_books:
             book.is_borrowed = False
             student.return_book(book)
             print(f"{student.name} returned' {book.title}'.")
         else:
             print("this book is not borrowed by any student") 
             
    def display_books(self):
         print("\nLibrabry BOOKS")
         for book in self.books.value():
             print(book)              
             
             
#main program    
                    