from datetime import datetime


def create_borrower_record(name, library_id, membership_date):
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Borrower name cannot be empty.")
    if not (
        isinstance(library_id, str)
        and library_id.startswith("B")
        and library_id[1:].isdigit()
    ):
        raise ValueError("Library ID must start with 'B' followed by digits.")
    datetime.strptime(membership_date, "%Y-%m-%d")
    return (name.strip(), library_id, membership_date)


try:
    borrower_details = create_borrower_record("John Doe", "B1023", "2025-10-15")
    try:
        borrower_details[0] = "Jane Doe"
    except TypeError as error:
        print("Immutability Exception Caught:", error)

    print("Total data fields:", len(borrower_details))
    for detail in borrower_details:
        print("-", detail)
except ValueError as val_err:
    print("Record Validation Error:", val_err)
