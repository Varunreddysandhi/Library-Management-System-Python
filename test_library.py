
import unittest
from library_system import LibrarySystem


class TestLibrarySystem(unittest.TestCase):

    def setUp(self):
        """Create a fresh library before every test."""
        self.library = LibrarySystem()

        self.library.add_book(
            "ISBN001",
            "Introduction to Algorithms",
            "Thomas H. Cormen"
        )

        self.library.add_book(
            "ISBN002",
            "Python Crash Course",
            "Eric Matthes"
        )

    def test_01_add_book(self):
        result = self.library.add_book(
            "ISBN003", "Computer Science", "John Smith"
        )
        self.assertEqual(
            result, "Book added successfully."
        )

    def test_02_duplicate_book(self):
        result = self.library.add_book(
            "ISBN001", "Duplicate Book", "Test Author"
        )
        self.assertEqual(
            result, "Error: Book already exists."
        )

    def test_03_search_existing_book(self):
        book = self.library.search_book("ISBN001")
        self.assertIsNotNone(book)
        self.assertEqual(
            book["title"], "Introduction to Algorithms"
        )

    def test_04_search_missing_book(self):
        result = self.library.search_book("ISBN999")
        self.assertIsNone(result)

    def test_05_search_by_title(self):
        results = self.library.search_by_title("Python")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["isbn"], "ISBN002")

    def test_06_case_insensitive_search(self):
        results = self.library.search_by_title("python")
        self.assertEqual(len(results), 1)

    def test_07_borrow_book(self):
        result = self.library.borrow_book("ISBN001")
        self.assertEqual(
            result, "Book borrowed successfully."
        )
        self.assertIn(
            "ISBN001", self.library.borrowed_books
        )

    def test_08_borrow_already_borrowed_book(self):
        self.library.borrow_book("ISBN001")
        result = self.library.borrow_book("ISBN001")
        self.assertEqual(
            result, "Error: Book is already borrowed."
        )

    def test_09_borrow_missing_book(self):
        result = self.library.borrow_book("ISBN999")
        self.assertEqual(
            result, "Error: Book not found."
        )

    def test_10_return_book(self):
        self.library.borrow_book("ISBN001")
        result = self.library.return_book("ISBN001")
        self.assertEqual(
            result, "Book returned successfully."
        )
        self.assertNotIn(
            "ISBN001", self.library.borrowed_books
        )

    def test_11_return_unborrowed_book(self):
        result = self.library.return_book("ISBN001")
        self.assertEqual(
            result,
            "Error: Book is not currently borrowed."
        )

    def test_12_reserve_book(self):
        self.library.borrow_book("ISBN001")

        result = self.library.reserve_book(
            "ISBN001", "Student A"
        )

        self.assertEqual(
            result, "Reservation added for Student A."
        )

    def test_13_duplicate_reservation(self):
        self.library.borrow_book("ISBN001")

        self.library.reserve_book(
            "ISBN001", "Student A"
        )

        result = self.library.reserve_book(
            "ISBN001", "Student A"
        )

        self.assertEqual(
            result,
            "Error: User already has a reservation."
        )

    def test_14_reservation_queue_fifo(self):
        self.library.borrow_book("ISBN001")

        self.library.reserve_book(
            "ISBN001", "Student A"
        )

        self.library.reserve_book(
            "ISBN001", "Student B"
        )

        first_result = self.library.return_book("ISBN001")

        self.assertEqual(
            first_result,
            "Book returned and issued to Student A."
        )

        second_result = self.library.return_book("ISBN001")

        self.assertEqual(
            second_result,
            "Book returned and issued to Student B."
        )

    def test_15_remove_book(self):
        result = self.library.remove_book("ISBN002")

        self.assertEqual(
            result, "Book removed successfully."
        )

        self.assertIsNone(
            self.library.search_book("ISBN002")
        )

    def test_16_remove_borrowed_book(self):
        self.library.borrow_book("ISBN001")

        result = self.library.remove_book("ISBN001")

        self.assertEqual(
            result, "Error: Book is currently borrowed."
        )

    def test_17_empty_book_details(self):
        result = self.library.add_book(
            "", "", ""
        )

        self.assertEqual(
            result,
            "Error: Book details cannot be empty."
        )

    def test_18_reserve_available_book(self):
        result = self.library.reserve_book(
            "ISBN001", "Student A"
        )

        self.assertEqual(
            result,
            "Book is available. No reservation needed."
        )

    def test_19_empty_username(self):
        self.library.borrow_book("ISBN001")

        result = self.library.reserve_book(
            "ISBN001", ""
        )

        self.assertEqual(
            result, "Error: Username cannot be empty."
        )

    def test_20_remove_missing_book(self):
        result = self.library.remove_book("ISBN999")

        self.assertEqual(
            result, "Error: Book not found."
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
