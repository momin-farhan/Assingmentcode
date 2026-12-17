
# ==========================================================
# Assignment 9: Searching and Sorting
# File: assignment_09.py
# ==========================================================

# AIM:
# Implement searching and sorting algorithms
# and compare their performance.


# ==========================================================
# SOFTWARE AND INSTALLATION REQUIREMENTS
# ==========================================================

# 1. Install Python 3:
#    https://www.python.org/downloads/
#
# 2. Install Visual Studio Code.
#
# 3. Install the Python extension by Microsoft.
#
# 4. This program uses the random module.
#
#    random is a built-in Python module.
#    No pip installation is required.
#
# 5. Verify Python installation:
#
#    python --version
#
# 6. Create a file named assignment_09.py.
#
# 7. Copy this program into the file.
#
# 8. Save the file using Ctrl + S.
#
# 9. Open the VS Code terminal and execute:
#
#    python assignment_09.py
#
# 10. No keyboard input is required.
#     The program uses predefined and randomly generated data.


# ==========================================================
# PART 1: IMPORT REQUIRED MODULE
# ==========================================================

# The random module is used for:
#
# 1. Selecting a random pivot in quick sort.
# 2. Generating random datasets.
# 3. Comparing sorting algorithm performance.

import random


# ==========================================================
# PART 2: LINEAR SEARCH
# ==========================================================

# Linear search checks every element sequentially
# until the required element is found.
#
# It works with sorted and unsorted arrays.
#
# Time Complexity:
# Best Case:    O(1)
# Average Case: O(n)
# Worst Case:   O(n)

def linear_search(a, key):

    # Initialize the comparison counter.

    comparisons = 0

    # enumerate() returns the index and value
    # of every element.

    for i, x in enumerate(a):

        comparisons += 1

        # Check whether the current value
        # matches the searching key.

        if x == key:

            return i, comparisons

    # Return -1 if the element is not found.

    return -1, comparisons


# ==========================================================
# PART 3: BINARY SEARCH
# ==========================================================

# Binary search repeatedly divides the search
# range into two halves.
#
# IMPORTANT:
# The input array must be sorted.
#
# Time Complexity:
# Best Case:    O(1)
# Average Case: O(log n)
# Worst Case:   O(log n)

def binary_search(a, key):

    # Initialize the lower and upper boundaries.

    low = 0

    high = len(a) - 1

    # Count the number of inspected positions.

    probes = 0

    # Continue while the search range is valid.

    while low <= high:

        # Calculate the middle index.

        mid = (low + high) // 2

        probes += 1

        # Check whether the middle element
        # matches the searching key.

        if a[mid] == key:

            return mid, probes

        # If the middle element is smaller,
        # search the right half.

        if a[mid] < key:

            low = mid + 1

        # Otherwise, search the left half.

        else:

            high = mid - 1

    return -1, probes


# ==========================================================
# PART 4: INTERPOLATION SEARCH
# ==========================================================

# Interpolation search estimates the expected
# position of the searching key.
#
# It works best with sorted numerical data
# containing approximately uniform values.
#
# Time Complexity:
# Best Case:    O(1)
# Average Case: O(log log n), for uniform data
# Worst Case:   O(n)

def interpolation_search(a, key):

    low = 0

    high = len(a) - 1

    probes = 0

    # Continue only if the key lies within
    # the current range of values.

    while low <= high and a[low] <= key <= a[high]:

        probes += 1

        # Prevent division by zero when both
        # boundary values are equal.

        if a[high] == a[low]:

            pos = low

        else:

            # Estimate the probable position
            # of the searching key.

            pos = low + (
                (key - a[low]) * (high - low)
                // (a[high] - a[low])
            )

        # Check the estimated position.

        if a[pos] == key:

            return pos, probes

        # Search the right side if the current
        # value is smaller than the key.

        if a[pos] < key:

            low = pos + 1

        # Otherwise, search the left side.

        else:

            high = pos - 1

    return -1, probes


# ==========================================================
# PART 5: BUBBLE SORT
# ==========================================================

# Bubble sort compares adjacent elements
# and swaps them when they are incorrectly ordered.
#
# After each pass, the largest remaining
# element moves towards the end.
#
# Time Complexity:
# Best Case:    O(n), with early termination
# Average Case: O(n^2)
# Worst Case:   O(n^2)

def bubble_sort(data, trace=False):

    # Create a copy to protect the original list.

    a = data[:]

    comparisons = 0

    # Perform multiple sorting passes.

    for i in range(len(a) - 1):

        # Track whether a swap occurred.

        swapped = False

        # The last i elements are already sorted.

        for j in range(len(a) - 1 - i):

            comparisons += 1

            # Compare two adjacent elements.

            if a[j] > a[j + 1]:

                # Swap the elements.

                a[j], a[j + 1] = a[j + 1], a[j]

                swapped = True

        # Display each pass when tracing is enabled.

        if trace:

            print(f" Pass {i + 1}: {a}")

        # If no swap occurred, the list is sorted.

        if not swapped:

            break

    # Return sorted list and comparison count.

    return a, comparisons


# ==========================================================
# PART 6: MERGE SORT
# ==========================================================

# Merge sort uses the divide-and-conquer technique.
#
# 1. Divide the list into two halves.
# 2. Recursively sort both halves.
# 3. Merge the sorted halves.
#
# Time Complexity:
# Best Case:    O(n log n)
# Average Case: O(n log n)
# Worst Case:   O(n log n)

def merge_sort(data):

    # Base condition:
    # A list with zero or one element
    # is already sorted.

    if len(data) <= 1:

        return data[:], 0

    # Calculate the middle position.

    mid = len(data) // 2

    # Recursively sort the left half.

    left, c1 = merge_sort(data[:mid])

    # Recursively sort the right half.

    right, c2 = merge_sort(data[mid:])

    # Create a list to store the merged result.

    result = []

    # Initialize indexes for both halves.

    i = 0

    j = 0

    # Combine comparison counts from recursion.

    comparisons = c1 + c2

    # Compare elements from both sorted halves.

    while i < len(left) and j < len(right):

        comparisons += 1

        # Insert the smaller element first.

        if left[i] <= right[j]:

            result.append(left[i])

            i += 1

        else:

            result.append(right[j])

            j += 1

    # Append any remaining elements.
    #
    # These elements are already sorted.

    return result + left[i:] + right[j:], comparisons


# ==========================================================
# PART 7: QUICK SORT
# ==========================================================

# Quick sort also uses divide and conquer.
#
# 1. Select a pivot element.
# 2. Partition elements around the pivot.
# 3. Recursively sort both partitions.
#
# This implementation uses:
# - Random pivot selection
# - Lomuto partitioning
#
# Time Complexity:
# Best Case:    O(n log n)
# Average Case: O(n log n)
# Worst Case:   O(n^2)

def quick_sort(data):

    # Copy the original list.

    a = data[:]

    comparisons = 0

    # Define an internal recursive function.

    def sort(low, high):

        # Access the comparison counter
        # from the enclosing function.

        nonlocal comparisons

        # Base condition.

        if low >= high:

            return

        # Select a random pivot index.

        p = random.randint(low, high)

        # Move the selected pivot to the end.

        a[p], a[high] = a[high], a[p]

        # Store the pivot value.

        pivot = a[high]

        # i tracks the position where the next
        # element smaller than or equal to
        # the pivot should be placed.

        i = low

        # Compare every element with the pivot.

        for j in range(low, high):

            comparisons += 1

            if a[j] <= pivot:

                # Move the smaller element
                # towards the left partition.

                a[i], a[j] = a[j], a[i]

                i += 1

        # Move the pivot to its correct position.

        a[i], a[high] = a[high], a[i]

        # Recursively sort the left partition.

        sort(low, i - 1)

        # Recursively sort the right partition.

        sort(i + 1, high)

    # Start sorting the complete list.

    sort(0, len(a) - 1)

    return a, comparisons


# ==========================================================
# PART 8: SET RANDOM SEED
# ==========================================================

# A fixed random seed makes the generated data
# and pivot selections reproducible when using
# the same Python version and execution sequence.

random.seed(42)


# ==========================================================
# PART 9: DEMONSTRATE SEARCHING ALGORITHMS
# ==========================================================

print("--- Searching ---")

# Create a sorted list.

data = [
    10, 20, 30, 40, 50,
    60, 70, 80, 90, 100
]

print("Array:", data)

# Search for two values:
#
# 80 exists in the array.
# 35 does not exist in the array.

for key in (80, 35):

    print(f"Key = {key} (index -1 means not found)")

    # Execute all three searching algorithms.

    for name, fn in (
        ("Linear", linear_search),
        ("Binary", binary_search),
        ("Interpolation", interpolation_search)
    ):

        # Each function returns:
        # 1. Index of the searching key.
        # 2. Number of checks performed.

        index, steps = fn(data, key)

        print(
            f" {name:<14} index = {index:>2}, "
            f"checks = {steps}"
        )


# ==========================================================
# PART 10: DEMONSTRATE SORTING ALGORITHMS
# ==========================================================

print("\n--- Sorting ---")

# Create an unsorted list.

nums = [64, 34, 25, 12, 22, 11, 90]

print("Input:", nums)

# Display each pass of bubble sort.

print("Bubble sort passes:")

bubble_sort(nums, trace=True)

# Execute all three sorting algorithms.

for name, fn in (
    ("Bubble", bubble_sort),
    ("Merge", merge_sort),
    ("Quick", quick_sort)
):

    # Index 0 contains the sorted list.
    # Index 1 contains the comparison count.

    print(f"{name:<6} sort: {fn(nums)[0]}")


# ==========================================================
# PART 11: PERFORMANCE COMPARISON
# ==========================================================

print("\n--- Comparison count on random data ---")

# Print formatted column headings.

print(
    f"{'n':>6}"
    f"{'Bubble':>12}"
    f"{'Merge':>10}"
    f"{'Quick':>10}"
)

# Compare sorting algorithms using
# three different input sizes.

for n in (100, 500, 1000):

    # Generate n unique random integers
    # between 0 and 9999.

    sample = random.sample(range(10000), n)

    # Execute each sorting algorithm using
    # the same input list.
    #
    # Index 1 returns the comparison count.

    counts = [
        fn(sample)[1]
        for fn in (
            bubble_sort,
            merge_sort,
            quick_sort
        )
    ]

    # Display the comparison counts.

    print(
        f"{n:>6}"
        f"{counts[0]:>12}"
        f"{counts[1]:>10}"
        f"{counts[2]:>10}"
    )


# ==========================================================
# END OF ASSIGNMENT 9
# ==========================================================
