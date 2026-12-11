books = ["The Alchemist", "1984", "Moby Dick", "Pride and Prejudice"]
print("Initial library catalog:", books)

def add_book(catalog, title):
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Book title must be a non-empty string.")
    clean_title = title.strip()
    if clean_title not in catalog:
        catalog.append(clean_title)

try:
    add_book(books, "To Kill a Mockingbird")
    add_book(books, "The Great Gatsby")
    add_book(books, "   ")
except ValueError as err:
    print("Input Validation Error:", err)

damaged_book = "Moby Dick"
try:
    if damaged_book not in books:
        raise ValueError(f"'{damaged_book}' was not found in the catalog.")
    books.remove(damaged_book)
except ValueError as err:
    print("Removal Error:", err)

books.sort()
print("Final sorted catalog:", books)