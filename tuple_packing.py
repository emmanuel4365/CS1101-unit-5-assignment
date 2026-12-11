def pack_book_info(title, author, year):
    if not title.strip() or not author.strip():
        raise ValueError("Title and author must be non-empty strings.")
    if not isinstance(year, int) or not (1000 <= year <= 2026):
        raise ValueError("Publication year must be a valid four-digit integer.")
    return title.strip(), author.strip(), year


try:
    book_info = pack_book_info("The Alchemist", "Paulo Coelho", 1988)
    title, author, publication_year = book_info
    print(f"Title: {title}\nAuthor: {author}\nPublication Year: {publication_year}")
except ValueError as err:
    print("Book Packing/Unpacking Error:", err)
