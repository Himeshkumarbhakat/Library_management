import utils

def calculate_fine(days_used, allowed_days):
    extra_days = days_used - allowed_days
    fine = 0

    for i in range(1, extra_days + 1):
        week = (i // 7) + 1
        fine += 10 * week

    return fine


def return_book():
    book_name = input("Enter book to return: ").strip().upper()

    if book_name not in utils.books:
        print("Book not found.")
        return

    if utils.books[book_name]["available"]:
        print("This book was not issued.")
        return

    used_days = int(input("Enter how many days you used the book: "))
    allowed_days = utils.books[book_name]["days"]

    if used_days <= allowed_days:
        print("Book returned on time. No fine.")
    else:
        fine = calculate_fine(used_days, allowed_days)
        print(f"Late return! Fine = ₹{fine}")

    # Reset book
    utils.books[book_name]["available"] = True
    utils.books[book_name]["student"] = ""
    utils.books[book_name]["days"] = 0

    print(f"Book '{book_name}' returned successfully.")