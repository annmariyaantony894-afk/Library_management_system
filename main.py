from database import create_table,add_book,view_books,search_book,update_book,delete_book

create_table()

print("================================")
print("     LIBRARY MANAGEMENT SYSTEM")
print("================================")

print("1. Add Book")
print("2. View Books")
print("3. Search Book")
print("4. Update Book")
print("5. Delete Book")
print("6. Exit")

while True:
    choice = input("Enter your choice: ")

    if choice == "1":
        title = input("Enter book name: ")
        author = input("Enter author name: ")
        quantity = int(input("Enter quantity: "))

        add_book(title, author, quantity)

    elif choice == "2":
        books = view_books()

        if books:
            for book in books:
                print("Book ID:", book[0])
                print("Title:", book[1])
                print("Author:", book[2])
                print("Quantity:", book[3])
                print("----------------------")
        else:
            print("No books found!")

    elif choice == "3":
        book_name = input("Enter book name to search: ")

        books = search_book(book_name)

        if books:
            for book in books:
                print("Book ID:", book[0])
                print("Title:", book[1])
                print("Author:", book[2])
                print("Quantity:", book[3])
        else:
            print("Book not found!")

    elif choice == "4":
        book_id = int(input("Enter Book ID to update: "))
        title = input("Enter new book name: ")
        author = input("Enter new author name: ")
        quantity = int(input("Enter new quantity: "))

        update_book(book_id, title, author, quantity)

    elif choice == "5":
        book_id= int(input("enter book id to delete:"))

        delete_book(book_id)

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")

    

    