
import csv
import gc
import random
import statistics
import time
import tracemalloc
from pathlib import Path

import matplotlib.pyplot as plt

from library_system import LibrarySystem
from optimized_library import OptimizedLibrarySystem


DATASET_SIZES = [1000, 5000, 10000, 25000, 50000]
SEARCH_COUNT = 1000
REPEATS = 5

RESULTS_DIR = Path("results")
RESULTS_DIR.mkdir(exist_ok=True)


def build_library(library_class, size):
    """
    Populate a library directly for lookup benchmarking.

    Direct loading isolates search performance from
    the original system's costly duplicate checks.
    """

    library = library_class()

    for i in range(size):

        isbn = f"ISBN{i:08d}"

        book = {
            "isbn": isbn,
            "title": f"Book {i}",
            "author": f"Author {i % 100}"
        }

        if isinstance(library, OptimizedLibrarySystem):
            library.books[isbn] = book
        else:
            library.books.append(book)

    return library


def measure_search(library, queries):
    """Measure median time for repeated search batches."""

    measurements = []

    for _ in range(REPEATS):

        start = time.perf_counter()

        for isbn in queries:
            library.search_book(isbn)

        end = time.perf_counter()

        measurements.append(end - start)

    return statistics.median(measurements)


def measure_memory(library_class, size):
    """Measure retained and peak traced Python memory."""

    gc.collect()

    tracemalloc.start()

    library = build_library(library_class, size)

    current, peak = tracemalloc.get_traced_memory()

    tracemalloc.stop()

    del library

    return current / (1024 ** 2), peak / (1024 ** 2)


def measure_insertion(library_class, size):
    """Measure insertion through the public add method."""

    measurements = []

    for _ in range(3):

        library = library_class()

        start = time.perf_counter()

        for i in range(size):

            library.add_book(
                f"INSERT{i}",
                f"Book {i}",
                "Author"
            )

        end = time.perf_counter()

        assert len(library.books) == size

        measurements.append(end - start)

    return statistics.median(measurements)


def save_results(filename, results):

    with open(
        RESULTS_DIR / filename,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file, fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)


def create_graphs(results, insertion_results):

    sizes = [r["dataset_size"] for r in results]

    original = [
        r["original_search_seconds"] * 1000
        for r in results
    ]

    optimized = [
        r["optimized_search_seconds"] * 1000
        for r in results
    ]

    # Graph 1: Search performance

    plt.figure(figsize=(9, 5))

    plt.plot(
        sizes, original,
        marker="o", label="Original"
    )

    plt.plot(
        sizes, optimized,
        marker="s", label="Optimized"
    )

    plt.yscale("log")
    plt.xlabel("Number of Books")
    plt.ylabel("Median Search Batch Time (ms, log scale)")
    plt.title("Original vs. Optimized Search Performance")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        RESULTS_DIR / "search_performance.png",
        dpi=300
    )

    plt.close()

    # Graph 2: Memory usage

    plt.figure(figsize=(9, 5))

    plt.plot(
        sizes,
        [r["original_memory_mib"] for r in results],
        marker="o",
        label="Original"
    )

    plt.plot(
        sizes,
        [r["optimized_memory_mib"] for r in results],
        marker="s",
        label="Optimized"
    )

    plt.xlabel("Number of Books")
    plt.ylabel("Retained Python Memory (MiB)")
    plt.title("Memory Consumption Comparison")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        RESULTS_DIR / "memory_comparison.png",
        dpi=300
    )

    plt.close()

    # Graph 3: Search speedup

    plt.figure(figsize=(9, 5))

    plt.bar(
        [str(n) for n in sizes],
        [r["search_speedup"] for r in results]
    )

    plt.xlabel("Number of Books")
    plt.ylabel("Speedup (Original / Optimized)")
    plt.title("Hash-Based Search Speedup")
    plt.tight_layout()

    plt.savefig(
        RESULTS_DIR / "search_speedup.png",
        dpi=300
    )

    plt.close()

    # Graph 4: Insertion performance

    plt.figure(figsize=(9, 5))

    insert_sizes = [
        r["dataset_size"] for r in insertion_results
    ]

    plt.plot(
        insert_sizes,
        [
            r["original_insertion_seconds"]
            for r in insertion_results
        ],
        marker="o",
        label="Original"
    )

    plt.plot(
        insert_sizes,
        [
            r["optimized_insertion_seconds"]
            for r in insertion_results
        ],
        marker="s",
        label="Optimized"
    )

    plt.yscale("log")
    plt.xlabel("Number of Books")
    plt.ylabel("Insertion Time (seconds, log scale)")
    plt.title("Book Insertion Performance")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        RESULTS_DIR / "insertion_performance.png",
        dpi=300
    )

    plt.close()


def main():

    results = []
    insertion_results = []

    print("=" * 65)
    print("LIBRARY MANAGEMENT SYSTEM - PERFORMANCE BENCHMARK")
    print("=" * 65)

    for size in DATASET_SIZES:

        print(f"\nDataset Size: {size:,} books")

        original = build_library(
            LibrarySystem, size
        )

        optimized = build_library(
            OptimizedLibrarySystem, size
        )

        rng = random.Random(42)

        # 80% existing IDs and 20% missing IDs.

        queries = [
            f"ISBN{rng.randrange(size):08d}"
            for _ in range(800)
        ]

        queries.extend(
            f"MISSING{i}" for i in range(200)
        )

        rng.shuffle(queries)

        # Verify equivalent search results.

        for isbn in queries:

            assert (
                original.search_book(isbn)
                == optimized.search_book(isbn)
            )

        original_time = measure_search(
            original, queries
        )

        optimized_time = measure_search(
            optimized, queries
        )

        del original, optimized

        original_memory, original_peak = measure_memory(
            LibrarySystem, size
        )

        optimized_memory, optimized_peak = measure_memory(
            OptimizedLibrarySystem, size
        )

        speedup = original_time / optimized_time

        result = {
            "dataset_size": size,
            "search_count": SEARCH_COUNT,
            "original_search_seconds": original_time,
            "optimized_search_seconds": optimized_time,
            "search_speedup": speedup,
            "original_memory_mib": original_memory,
            "optimized_memory_mib": optimized_memory,
            "original_peak_mib": original_peak,
            "optimized_peak_mib": optimized_peak
        }

        results.append(result)

        print(
            f"Original Search Time: "
            f"{original_time:.6f} seconds"
        )

        print(
            f"Optimized Search Time: "
            f"{optimized_time:.6f} seconds"
        )

        print(f"Search Speedup: {speedup:.2f}x")

        print(
            f"Original Memory: "
            f"{original_memory:.4f} MiB"
        )

        print(
            f"Optimized Memory: "
            f"{optimized_memory:.4f} MiB"
        )

        print("Search correctness: PASSED")

    print("\nINSERTION PERFORMANCE")

    # Smaller insertion datasets keep the quadratic
    # baseline's construction cost manageable.

    for size in [1000, 5000, 10000]:

        original_time = measure_insertion(
            LibrarySystem, size
        )

        optimized_time = measure_insertion(
            OptimizedLibrarySystem, size
        )

        insertion_results.append({
            "dataset_size": size,
            "original_insertion_seconds": original_time,
            "optimized_insertion_seconds": optimized_time,
            "insertion_speedup": (
                original_time / optimized_time
            )
        })

        print(f"\nDataset: {size:,} books")

        print(f"Original: {original_time:.6f}s")
        print(f"Optimized: {optimized_time:.6f}s")

    save_results(
        "benchmark_results.csv", results
    )

    save_results(
        "insertion_results.csv", insertion_results
    )

    create_graphs(results, insertion_results)

    print("\n" + "=" * 65)
    print("BENCHMARK COMPLETED SUCCESSFULLY")
    print("CSV files and graphs saved in the results folder.")
    print("=" * 65)


if __name__ == "__main__":
    main()
