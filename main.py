from addbook import add_book
from showbook import show_book
from returnbook import return_book
from issuebook import issued_books
def library():
    while True:
        print('\n1. Add Book')
        print('\n2. Show Book')
        print('\n3. Issue Book')
        print('\n4. Return Book')
        print('\n5. Exit')
    
    #user choise
        choise=int(input("Enter your choise: "))
    
        if choise==1:
            add_book()
        elif choise==2:
            show_book()
        elif choise==3:
            issued_books()
        elif choise==4:
            return_book()
        elif choise==5:
            print("Thank you")
            break
        else:
            print("Invalid choise")
library()