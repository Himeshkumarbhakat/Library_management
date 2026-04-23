import utils

def add_book():
    book_name = input("Enter book name: ").strip().upper()

    if book_name in utils.books:
        print("Book already exists.")
    else:
        utils.books[book_name] = {
            "available": True,
            "student": "",
            "days": 0
        }
        print(f"Book '{book_name}' added successfully.")