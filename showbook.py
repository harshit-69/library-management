from utils import books
def show_book():
    if len(books)==0:
        print("No books avilable")
    else:
        for book in books:
            print(book)
    