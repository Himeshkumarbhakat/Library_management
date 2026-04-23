import utils

def show_book():
    if len(utils.books) == 0:
        print("No books available.")
    else:
        print("\n📚 Library Books:\n")
        for book, data in utils.books.items():
            status = "Available" if data["available"] else "Issued"
            print(f"{book} → {status}")