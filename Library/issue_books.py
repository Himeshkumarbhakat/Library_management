import utils

def issue_book():
    book_name = input("Enter book to issue: ").strip().upper()

    if book_name not in utils.books:
        print("Book not found.")
        return

    if not utils.books[book_name]["available"]:
        print("Book already issued.")
        return

    student = input("Enter student name: ").strip()
    days = int(input("Enter number of days: "))

    utils.books[book_name]["available"] = False
    utils.books[book_name]["student"] = student
    utils.books[book_name]["days"] = days

    print(f"Book '{book_name}' issued to {student} for {days} days.")