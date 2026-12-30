# Smart Novel Bookshelf
# Version 1.0

shelves = {}
books = []
next_book_id = 1

def create_shelf(shelf_name):
    shelf_name = shelf_name.strip()

    if shelf_name == "":
        print("Shelf name cannot be empty.")

    elif shelf_name in shelves:
        print("Shelf already exists.")

    else:
        shelves[shelf_name] = []
        print("Shelf created successfully.")
