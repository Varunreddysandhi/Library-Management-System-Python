
import unittest
import test_library
from optimized_library import OptimizedLibrarySystem


class TestOptimizedLibrary(
    test_library.TestLibrarySystem
):

    def setUp(self):
        """Initialize the optimized library."""

        self.library = OptimizedLibrarySystem()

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

    def test_21_large_dataset(self):

        for i in range(10000):
            self.library.add_book(
                f"LARGE{i}",
                f"Book {i}",
                "Test Author"
            )

        self.assertEqual(
            len(self.library.books), 10002
        )

    def test_22_large_dataset_search(self):

        for i in range(10000):
            self.library.add_book(
                f"BOOK{i}",
                f"Title {i}",
                "Test Author"
            )

        result = self.library.search_book("BOOK9999")

        self.assertIsNotNone(result)

        self.assertEqual(
            result["isbn"], "BOOK9999"
        )

    def test_23_large_dataset_deletion(self):

        for i in range(1000):
            self.library.add_book(
                f"DEL{i}", f"Book {i}", "Author"
            )

        self.library.remove_book("DEL999")

        self.assertIsNone(
            self.library.search_book("DEL999")
        )

    def test_24_large_reservation_queue(self):

        self.library.borrow_book("ISBN001")

        for i in range(1000):
            self.library.reserve_book(
                "ISBN001", f"Student{i}"
            )

        self.assertEqual(
            len(self.library.reservations["ISBN001"]),
            1000
        )

        self.assertEqual(
            len(
                self.library.reservation_users["ISBN001"]
            ),
            1000
        )

    def test_25_large_queue_fifo(self):

        self.library.borrow_book("ISBN001")

        for i in range(1000):
            self.library.reserve_book(
                "ISBN001", f"Student{i}"
            )

        for i in range(1000):

            result = self.library.return_book("ISBN001")

            self.assertEqual(
                result,
                f"Book returned and issued to Student{i}."
            )

    def test_26_duplicate_large_queue(self):

        self.library.borrow_book("ISBN001")

        for i in range(1000):
            self.library.reserve_book(
                "ISBN001", f"Student{i}"
            )

        result = self.library.reserve_book(
            "ISBN001", "Student999"
        )

        self.assertEqual(
            result,
            "Error: User already has a reservation."
        )

    def test_27_empty_catalog(self):

        library = OptimizedLibrarySystem()

        self.assertIsNone(
            library.search_book("ISBN001")
        )

    def test_28_reservation_cleanup(self):

        self.library.borrow_book("ISBN001")

        self.library.reserve_book(
            "ISBN001", "Student A"
        )

        self.library.return_book("ISBN001")

        self.assertNotIn(
            "ISBN001", self.library.reservations
        )

        self.assertNotIn(
            "ISBN001", self.library.reservation_users
        )

    def test_29_invalid_data_type(self):

        result = self.library.add_book(
            12345, "Book", "Author"
        )

        self.assertEqual(
            result,
            "Error: Book details cannot be empty."
        )

    def test_30_empty_title(self):

        result = self.library.add_book(
            "ISBN003", "", "Author"
        )

        self.assertEqual(
            result,
            "Error: Book details cannot be empty."
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
