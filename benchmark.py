"""
Benchmark your sort implementations against Python's built-in sorted().

Fill in the benchmark loop to time each algorithm on lists of size 100,
1,000, and 10,000, then print a table of results.
"""

import random
import time

from sorts import bubble_sort, insertion_sort, merge_sort


def time_sort(sort_fn, data):
    arr = list(data)  # work on a copy so we don't affect later runs
    t0 = time.time()
    sort_fn(arr)
    return (time.time() - t0) * 1000  # ms


if __name__ == "__main__":
    sizes = [100, 1000, 10000]
    algorithms = {
        "bubble_sort": bubble_sort,
        "insertion_sort": insertion_sort,
        "merge_sort": merge_sort,
        "sorted (builtin)": lambda arr: sorted(arr),
    }

    # TODO: for each size, generate a random list and time each algorithm.
    # Print a table of results.
