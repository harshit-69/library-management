from utils import books_issued, books
def issued_books():
    book_name=input("Enter the book").strip().upper()
    if book_name in books:
        books.remove(book_name)
        books_issued.append(book_name)
    else:
        print("Book not avilable")
        