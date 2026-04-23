from utils import books,books_issued

def return_book():
    book_return=input("Enter book to return")
    if book_return in books_issued:
        books_issued.remove(book_return)
        books.append(book_return)
    else:
        print("Invalid book to return")