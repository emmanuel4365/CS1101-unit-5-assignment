borrowed_books = [23, 19, 31, 27, 22, 30, 25]


def update_weekly_stat(stats_list, week_number, new_count):
    if not isinstance(new_count, int) or new_count < 0:
        raise ValueError("Borrowed book count must be a non-negative integer.")
    index = week_number - 1
    if index < 0 or index >= len(stats_list):
        raise IndexError(f"Week {week_number} is out of range.")
    stats_list[index] = new_count


try:
    if len(borrowed_books) < 5:
        raise IndexError("Insufficient weekly records to slice weeks 2 to 5.")
    weeks_2_to_5 = borrowed_books[1:5]
    update_weekly_stat(borrowed_books, week_number=1, new_count=20)
    print("Updated weekly borrowing list:", borrowed_books)
    print("Records from Week 2 to Week 5:", weeks_2_to_5)
except (IndexError, ValueError) as err:
    print("Statistics Error:", err)
