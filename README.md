# Sorting Algorithms

Implement three classic sorting algorithms from scratch — **Bubble Sort**, **Insertion Sort**, and **Merge Sort** — then benchmark them against Python's built-in `sorted()` to see Big O in the wild.

## Requirements

1. **Pseudocode first.**  Merge Sort in particular is tricky — sketch out the split / recurse / merge steps before writing Python.

2. **Implement `bubble_sort(arr)`** in `sorts.py`.  Use the `swapped` flag for early exit so an already-sorted input runs in `O(N)`.

3. **Implement `insertion_sort(arr)`** in `sorts.py`.

4. **Implement `merge_sort(arr)`** in `sorts.py`.  This will need a helper `merge(left, right)` function.

5. **Pick a convention and stick with it**: all three functions return a new sorted list **or** all three sort in place.  Document your choice at the top of `sorts.py`.

6. **Write tests** in `tests.py` covering at least:
   - Empty list
   - Single-element list
   - Already-sorted input
   - Reverse-sorted input
   - Random order with duplicates

7. **Benchmark** in `benchmark.py`.  Time all three algorithms plus Python's built-in `sorted()` on lists of size 100, 1,000, and 10,000.  Print a table of results.

## Things to think about
- Bubble Sort and Insertion Sort are both `O(N^2)` average case.  When would you pick one over the other?
- Merge Sort is `O(N log N)` but uses extra memory.  When does that trade-off matter?
- For 1,000 items, Bubble Sort does roughly 1M comparisons; Merge Sort does ~10K.  Run your benchmark — does the actual ratio match what Big O predicts?
- Why does Python's `sorted()` crush all three on real workloads?  (Look up Timsort if you're curious.)

## Stretch
- **Quick Sort**: implement it.  Why is its worst case `O(N^2)` even though the average is `O(N log N)`?
- **Counting Sort** or **Radix Sort**: implement one of the non-comparison sorts.  What's its complexity, and what constraints does it require?
- **Stability**: which of your three sorts are *stable*?  Write a test that demonstrates the difference (sort a list of tuples by the first field; check whether equal-first-field items keep their original relative order).

> Stuck? Have a code error? Use the ["4 Before Me"](https://docs.google.com/document/d/1nseOs5oabYBKNHfwJZNAR7GlU0zkZxNagsw63AD7XV0/edit) debugging checklist to help you solve it!
