class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author
        self.is_availble = True

    def __str__(self):
        Status = "Availble" if self .is_availble else "Not Availble"
        return f"(self.title) by (self.author) [(stastus)]"
class Library:
    def __init__(self):
        self.book = []

    def add_book(self,book):
        self.book.append(book)
        print(f"'(book.title)' added to the library.")

    def remove_book(self,title):
        for book is self.book:
            if 



    def borrow_book(self,title):
        book = self.search_book(title)
        if book and book.is_availble:
           print(f"You borrowed '{book.title}'.")
        elif book:
           print(f"'{book.title}' is already borrowed.")

    def return_book(self,title):
        book = self.search_book(title)
        if book and not book.is_availble:
            book.is_avialble = True








       1 -> Display All Books
       2 -> Add a Book
       3 -> Remove a Book
       4 -> Search a Book
       5 -> Borrow a Book
       6 -> Return a Book
