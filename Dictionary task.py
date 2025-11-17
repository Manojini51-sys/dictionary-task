# ------------------------------
# PERSONAL LIBRARY SYSTEM (Dict Only)
# ------------------------------

# Main library dictionary
# Key = Book ID, Value = Book information (another dictionary)
library = {}

# -----------------------------------
# ADD A BOOK
# -----------------------------------
def add_book(book_id, title, author, year, genre):
    if book_id in library:
        print("Book ID already exists.")
        return

    library[book_id] = {
        "title": title,
        "author": author,
        "year": year,
        "genre": genre
    }
    print("Book added successfully!")


# -----------------------------------
# REMOVE A BOOK
# -----------------------------------
def remove_book(book_id):
    if book_id in library:
        del library[book_id]
        print("Book removed.")
    else:
        print("Book not found.")


# -----------------------------------
# SEARCH FOR BOOKS (by any field)
# -----------------------------------
def search_books(key, value):
    results = {}

    for book_id, info in library.items():
        if info.get(key) == value:
            results[book_id] = info

    return results


# -----------------------------------
# UPDATE BOOK INFORMATION
# -----------------------------------
def update_book(book_id, field, new_value):
    if book_id not in library:
        print("Book not found.")
        return

    if field not in library[book_id]:
        print("Invalid field.")
        return

    library[book_id][field] = new_value
    print("Book updated.")


# -----------------------------------
# GENERATE REPORT
# -----------------------------------
def generate_report():
    print("\n---- LIBRARY REPORT ----")
    for book_id, info in library.items():
        print(f"ID: {book_id}")
        for key, value in info.items():
            print(f"  {key.capitalize()}: {value}")
        print()
    print("-------------------------")


# -----------------------------------
# STATISTICS
# -----------------------------------
def library_stats():
    stats = {
        "total_books": len(library),
        "by_genre": {},
        "by_author": {}
    }

    for book in library.values():
        # Count genres
        g = book["genre"]
        stats["by_genre"][g] = stats["by_genre"].get(g, 0) + 1

        # Count authors
        a = book["author"]
        stats["by_author"][a] = stats["by_author"].get(a, 0) + 1

    return stats


# -----------------------------------
# EXAMPLE USAGE
# -----------------------------------

add_book("B001", "1984", "George Orwell", 1949, "Dystopian")
add_book("B002", "The Hobbit", "J.R.R. Tolkien", 1937, "Fantasy")
add_book("B003", "Animal Farm", "George Orwell", 1945, "Political Satire")

update_book("B003", "genre", "Satire")

remove_book("B002")

print("\nSearch by author: George Orwell")
print(search_books("author", "George Orwell"))

generate_report()

print("\nLibrary Statistics:")
print(library_stats())
