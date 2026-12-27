from abc import ABC, abstractmethod

class Book(ABC):
    def __init__(self, book_id, book_name, author_name):
        self.book_id = book_id
        self.book_name = book_name
        self.author_name = author_name
        self.availability = {
            'status' : True,
            'reader' : None
        }
        
class StoryBook(Book):
    def get_book_details(self):
        print(f'Book Name: {self.book_name}, Author Name: {self.author_name}')
        
class Encyclopedia(Book):
    def get_book_details(self):
        print(f'Book Name: {self.book_name}, Author Name: {self.author_name}')
        
class BookDB:
    def __init__(self):
        self.storage = []
        
    def add_book(self, book):
        self.storage.append(book)
        
    def remove_book(self, book):
        self.storage.remove(book)        
        
class Librarian:
    def __init__(self, id, name, bookDB, librarian_view):
        self.librarian_id = id
        self.librarian_name = name
        self.BookDB = bookDB
        self.LibrarianView = librarian_view
    
    def add_book_to_database(self, book):
        self.BookDB.add_book(book)
    
    def remove_book_from_database(self, book):
        self.BookDB.remove_book(book)
    
    def diaplay_all_books_for_librarian(self):
        self.LibrarianView.display_books()
        
class View(ABC):
    def __init__(self, bookDB):
        self.BookDB = bookDB
        
    @abstractmethod
    def display_books(self):
        pass

class LibrarianView(View):
    def display_books(self):
        for book in self.BookDB.storage:
            print(f'Book ID: {book.book_id}')
            print(f'Book Name: {book.book_name}')
            print(f'Book Author: {book.author_name}')
            print(f"Availability Status: {book.availability['status']}")
            print(f"Current Reader: {book.availability['reader']}")

class UserView(View):
    def display_books(self):
        for book in self.BookDB.storage:
            print(f'Book Name: {book.book_name}')
            print(f'Book Author: {book.author_name}')
            print(f"Availability Status: {book.availability['status']}")
    
class Operations(ABC):
    def __init__(self, book_db, user):
        self.BookDB = book_db
        self.user = user
    
class Borrow(Operations):
    def borrow_book(self, nameOfBook):
        for book in self.BookDB.storage:
            if book.book_name == nameOfBook and book.availability['status'] == True:
                book.availability['status'] = False
                book.availability['reader'] = self.user
                self.user.borrowed_books.append(book)
     
                
class Return(Operations):
    def return_book(self, nameOfBook):
        for book in self.BookDB.storage:
            if book.book_name == nameOfBook and book.availability['reader'] == self.user:
                book.availability['status'] = True
                book.availability['reader'] = None
                self.user.borrowed_books.remove(book)

class User:
    def __init__(self, user_id, user_name, user_view, borrow_object, return_object):
        self.user_id = user_id
        self.user_name = user_name
        self.borrowed_books = []                
        self.UserView = user_view
        self.borrow_object = borrow_object
        self.return_object = return_object
        
    def display_all_books_for_user(self):
        self.UserView.display_books()
        
    def borrow_book(self, nameOfBook):
        self.borrow_object.borrow_book(nameOfBook)
        
    def return_book(self, nameOfBook):
        self.return_object.return_book(nameOfBook)   
        
# 1. Create Database
book_db = BookDB()

# 2. Create Views
librarian_view = LibrarianView(book_db)
user_view = UserView(book_db)

# 3. Create Librarian
librarian = Librarian(1, "John", book_db, librarian_view)

# 4. Create User (temporarily pass None)
user = User(101, "Rudalph", user_view, None, None)

# 5. Create Borrow and Return objects
borrow_object = Borrow(book_db, user)
return_object = Return(book_db, user)

# 6. Inject Borrow and Return objects into User
user.borrow_object = borrow_object
user.return_object = return_object

book1 = StoryBook(1, "Harry Potter", "J.K. Rowling")
book2 = Encyclopedia(2, "World History", "John Smith")
book3 = StoryBook(3, "The Hobbit", "J.R.R. Tolkien")

librarian.add_book_to_database(book1)
librarian.add_book_to_database(book2)
librarian.add_book_to_database(book3)

librarian.diaplay_all_books_for_librarian()
user.display_all_books_for_user()

user.borrow_book("Harry Potter")
print(user.borrowed_books)        

user.display_all_books_for_user()

user.return_book("Harry Potter")
print(user.borrowed_books)

librarian.diaplay_all_books_for_librarian()