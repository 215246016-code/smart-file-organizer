
# Smart Novel Bookshelf
# Version 1.0

shelves = {}
books = []
next_book_id = 1


# Create a custom bookshelf
def create_shelf(shelf_name):
    shelf_name = shelf_name.strip()

    if shelf_name == "":
        print("Shelf name cannot be empty.")

    elif shelf_name in shelves:
        print("Shelf already exists.")

    else:
        shelves[shelf_name] = []
        print("Shelf created successfully.")


# Add a book to the bookshelf
def add_book(title, author, shelf_name, keywords):
    global next_book_id

    title = title.strip()
    author = author.strip()
    shelf_name = shelf_name.strip()

    # Validate book title
    if title == "":
        print("Book title cannot be empty.")
        return

    # Handle unknown authors
    if author == "":
        author = "Unknown"

    # Check if the shelf exists
    if shelf_name not in shelves:
        print("Shelf does not exist.")
        return

    # Prevent duplicate books
    for existing_book in books:
        if (existing_book["title"].lower() == title.lower()
            and existing_book["author"].lower() == author.lower()):
            print("Book already exists.")
            return

    # Create a book record
    book = {
        "id": next_book_id,
        "title": title,
        "author": author,
        "shelf": shelf_name,
        "keywords": keywords,
        "progress": 0,
        "finished": False
    }

    # Add the book to the library
    books.append(book)

    # Add the book ID to its bookshelf
    shelves[shelf_name].append(next_book_id)

    # Generate the next book ID
    next_book_id += 1

    print("Book added successfully.")


def display_shelves():
    print("===== My Bookshelves =====")

    if len(shelves) == 0:
        print("No bookshelves available.")
        return

    for shelf_name, book_ids in shelves.items():
        print(f"{shelf_name}: {len(book_ids)} books")

    print(f"\nTotal bookshelves: {len(shelves)}")
    print(f"Total books: {len(books)}")


def search_books(keyword):
    keyword = keyword.strip().lower()
    results = []

    for book in books:
        if (keyword in book["title"].lower()
            or keyword in book["author"].lower()
            or keyword in book["shelf"].lower()
            or keyword in " ".join(book["keywords"]).lower()):

            results.append(book)

    return results

def display_search_results(keyword):
    results = search_books(keyword)

    if results == []:
        print("No matching books found.")
        return

    print(f"{len(results)} books found.")

    for book in results:
        print(f"\nBook ID: {book['id']}")
        print(f"Title: {book['title']}")
        print(f"Author: {book['author']}")
        print(f"Bookshelf: {book['shelf']}")

