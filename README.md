
# Library Management System Using Python

## Project Overview

This project demonstrates the design, implementation,
and optimization of Python data structures for an
academic library management system.

## Objectives

- Implement efficient library management operations.
- Demonstrate practical applications of data structures.
- Validate functionality through automated testing.
- Evaluate performance and scalability.
- Optimize data retrieval in subsequent project phases.

## Data Structures

- List: Initial book catalog storage.
- Dictionary: Book records and reservation mapping.
- Set: Tracking borrowed books.
- Deque: FIFO reservation management.

## Features

- Add books
- Remove books
- Search books by ISBN
- Search books by title
- Borrow and return books
- Manage reservations
- Validate invalid inputs
- Prevent duplicate book records

## Project Files

- library_system.py: Core application implementation.
- main.py: Application demonstration.
- test_library.py: Automated unit tests.
- README.md: Project documentation.

## Requirements

Python 3

No external packages are required for the current
proof-of-concept implementation.

## Running the Application

    py main.py

## Running Automated Tests

    py -m unittest test_library -v

## Testing

The project includes 20 automated test cases covering
normal operations, invalid inputs, duplicate records,
and FIFO reservation processing.

## Current Limitations

- Data is stored in memory.
- ISBN searches use linear searching.
- Multiple physical copies are not supported.
- Complete borrower account tracking is not implemented.

## Future Improvements

- Hash table-based catalog indexing.
- Improved keyword searching.
- Performance benchmarking.
- Memory consumption analysis.
- Scalability testing.
- Persistent data storage.

## Author

Varun Reddy Sandhi 

University of the Cumberlands
