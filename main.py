
from library_system import LibrarySystem


def main():

    library = LibrarySystem()

    print("=" * 50)
    print("LIBRARY MANAGEMENT SYSTEM")
    print("=" * 50)

    print("\n1. Adding Books")
    print(library.add_book(
        "ISBN001",
        "Introduction to Algorithms",
        "Thomas H. Cormen"
    ))

    print(library.add_book(
        "ISBN002",
        "Python Crash Course",
        "Eric Matthes"
    ))

    print(library.add_book(
        "ISBN003",
        "Data Structures and Algorithms",
        "Michael Goodrich"
    ))

    print("\n2. Displaying All Books")
    library.display_books()

    print("\n3. Searching for a Book")
    print(library.search_book("ISBN002"))

    print("\n4. Searching by Title")
    print(library.search_by_title("Python"))

    print("\n5. Borrowing a Book")
    print(library.borrow_book("ISBN001"))

    print("\n6. Reserving a Book")
    print(library.reserve_book("ISBN001", "Student A"))

    print("\n7. Returning a Book")
    print(library.return_book("ISBN001"))

    print("\n8. Removing a Book")
    print(library.remove_book("ISBN003"))

    print("\n9. Testing an Invalid ISBN")
    print(library.borrow_book("ISBN999"))

    print("\n10. Final Library Status")
    library.display_books()

    print("\nProgram completed successfully.")


if __name__ == "__main__":
    main()
