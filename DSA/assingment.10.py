
# ==========================================================
# Assignment 10: Heaps and Hashing
# File: assignment_10.py
# ==========================================================

# AIM:
# Implement min heaps, max heaps, hash functions
# and collision-handling techniques.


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
# 4. No external libraries are required.
#
# 5. No pip installation is required.
#
# 6. Verify Python installation:
#
#    python --version
#
# 7. Create a file named assignment_10.py.
#
# 8. Copy this program into the file.
#
# 9. Save the file using Ctrl + S.
#
# 10. Open the VS Code terminal and execute:
#
#     python assignment_10.py
#
# 11. No keyboard input is required.
#     The program uses predefined sample data.


# ==========================================================
# PART 1: CREATE HEAP CLASS
# ==========================================================

# A heap is a complete binary tree.
#
# Min Heap:
# The smallest element is stored at the root.
#
# Max Heap:
# The largest element is stored at the root.
#
# This implementation uses a Python list
# to represent the binary tree.


class Heap:

    def __init__(self, is_min=True):

        # Create an empty list to store heap elements.

        self.a = []

        # True represents a min heap.
        # False represents a max heap.

        self.is_min = is_min


    # ======================================================
    # PART 2: COMPARE HEAP ELEMENTS
    # ======================================================

    def higher(self, i, j):

        # Determine whether the element at index i
        # should appear above the element at index j.
        #
        # Min heap: smaller elements have priority.
        # Max heap: larger elements have priority.

        return (
            self.a[i] < self.a[j]
            if self.is_min
            else self.a[i] > self.a[j]
        )


    # ======================================================
    # PART 3: INSERT ELEMENT INTO HEAP
    # ======================================================

    def insert(self, x):

        # Insert the new element at the end.

        self.a.append(x)

        # Get the index of the inserted element.

        i = len(self.a) - 1

        # Parent index formula:
        #
        # parent = (i - 1) // 2
        #
        # Move the inserted element upwards
        # until the heap property is restored.
        #
        # This operation is called sift-up.

        while i > 0 and self.higher(i, (i - 1) // 2):

            parent = (i - 1) // 2

            # Swap the element with its parent.

            self.a[i], self.a[parent] = (
                self.a[parent],
                self.a[i]
            )

            # Continue checking from the parent.

            i = parent


    # ======================================================
    # PART 4: EXTRACT ROOT ELEMENT
    # ======================================================

    def extract(self):

        # Prevent extraction from an empty heap.

        if not self.a:

            raise IndexError("Heap is empty")

        # Store the root element.
        #
        # Remove the last element from the list.

        root, last = self.a[0], self.a.pop()

        # If elements remain in the heap,
        # move the last element to the root.

        if self.a:

            self.a[0] = last

            # Restore the heap property.

            self.sift_down(0)

        # Return the removed root.
        #
        # Min heap returns the smallest element.
        # Max heap returns the largest element.

        return root


    # ======================================================
    # PART 5: SIFT DOWN OPERATION
    # ======================================================

    def sift_down(self, i):

        # Calculate the number of heap elements.

        n = len(self.a)

        while True:

            # Assume the current element
            # is already in the correct position.

            best = i

            # Binary tree child index formulas:
            #
            # Left child  = 2 * i + 1
            # Right child = 2 * i + 2

            for child in (2 * i + 1, 2 * i + 2):

                # Check whether the child exists
                # and has higher priority.

                if child < n and self.higher(child, best):

                    best = child

            # If the current element has the
            # correct priority, stop.

            if best == i:

                return

            # Swap the current element with
            # the higher-priority child.

            self.a[i], self.a[best] = (
                self.a[best],
                self.a[i]
            )

            # Continue from the new position.

            i = best


# ==========================================================
# PART 6: DIVISION HASH FUNCTION
# ==========================================================

# Hashing converts a key into a table index.
#
# Division method formula:
#
# hash(key) = key % table_size
#
# Example:
#
# 1234 % 11 = 2


def hash_division(key, m):

    return key % m


# ==========================================================
# PART 7: MID-SQUARE HASH FUNCTION
# ==========================================================

# Steps:
#
# 1. Calculate the square of the key.
# 2. Convert the square into a string.
# 3. Extract the middle digits.
# 4. Apply the modulo operation.


def hash_mid_square(key, m):

    # Calculate the square of the key.

    sq = str(key * key)

    # Find the middle position.

    mid = len(sq) // 2

    # Extract the middle digits and
    # convert them into a table index.

    return int(
        sq[max(0, mid - 1):mid + 1]
    ) % m


# ==========================================================
# PART 8: FOLDING HASH FUNCTION
# ==========================================================

# Folding divides a key into smaller groups.
#
# Example:
#
# Key = 1234
#
# Groups = 12 and 34
#
# Sum = 12 + 34 = 46
#
# Hash index = 46 % 11 = 2


def hash_folding(key, m):

    # Convert the key into a string.

    s = str(key)

    # Divide the string into two-digit groups,
    # convert each group into an integer,
    # calculate the sum and apply modulo.

    return sum(
        int(s[i:i + 2])
        for i in range(0, len(s), 2)
    ) % m


# ==========================================================
# PART 9: HASH TABLE USING CHAINING
# ==========================================================

# A collision occurs when two or more keys
# generate the same hash index.
#
# Chaining handles collisions by storing
# multiple records inside the same bucket.
#
# Each bucket is represented using a list.


class ChainingHashTable:

    def __init__(self, size=7):

        # Create independent empty buckets.
        #
        # Default table size is 7.

        self.table = [
            [] for _ in range(size)
        ]


    # ======================================================
    # PART 10: FIND HASH BUCKET
    # ======================================================

    def bucket(self, key):

        # Calculate the hash index using
        # the division method.

        return self.table[
            hash_division(key, len(self.table))
        ]


    # ======================================================
    # PART 11: INSERT OR UPDATE RECORD
    # ======================================================

    def put(self, key, value):

        # Find the appropriate bucket.

        b = self.bucket(key)

        # Check whether the key already exists.

        for i, (k, _) in enumerate(b):

            if k == key:

                # Update the existing record.

                b[i] = (key, value)

                return

        # Insert a new key-value pair.

        b.append((key, value))


    # ======================================================
    # PART 12: SEARCH RECORD
    # ======================================================

    def get(self, key):

        # Search only inside the appropriate bucket.
        #
        # next() returns the first matching value.
        #
        # If the key does not exist,
        # return None.

        return next(
            (
                v
                for k, v in self.bucket(key)
                if k == key
            ),
            None
        )


    # ======================================================
    # PART 13: REMOVE RECORD
    # ======================================================

    def remove(self, key):

        # Find the appropriate bucket.

        b = self.bucket(key)

        # Search for the matching key.

        for i, (k, _) in enumerate(b):

            if k == key:

                # Delete the matching record.

                del b[i]

                return True

        # Return False if the key is not found.

        return False


    # ======================================================
    # PART 14: DISPLAY HASH TABLE
    # ======================================================

    def show(self):

        # Display each bucket with its index.

        for i, b in enumerate(self.table):

            print(f" [{i}] {b}")


# ==========================================================
# PART 15: HASH TABLE USING LINEAR PROBING
# ==========================================================

# Linear probing handles collisions by
# checking the next available table position.
#
# Formula:
#
# index = (hash(key) + step) % table_size
#
# Unlike chaining, each position stores
# only one key.


class LinearProbingTable:

    # EMPTY represents an unused position.
    #
    # DELETED represents a position from
    # which an element has been removed.

    EMPTY, DELETED = None, "<deleted>"


    def __init__(self, size=11):

        # Initialize all positions as empty.

        self.slots = [self.EMPTY] * size


    # ======================================================
    # PART 16: GENERATE PROBING POSITIONS
    # ======================================================

    def probe(self, key):

        # Calculate the original hash index.

        start = key % len(self.slots)

        # Check each position at most once.
        #
        # The modulo operation allows probing
        # to continue from the beginning
        # after reaching the end of the table.

        for step in range(len(self.slots)):

            yield (start + step) % len(self.slots)


    # ======================================================
    # PART 17: SEARCH ELEMENT
    # ======================================================

    def search(self, key):

        # Check positions in probing order.

        for i in self.probe(key):

            # An unused position means
            # the searching key does not exist.

            if self.slots[i] is self.EMPTY:

                return -1

            # Return the index if the key is found.

            if self.slots[i] == key:

                return i

        # Return -1 if the key is not found.

        return -1


    # ======================================================
    # PART 18: INSERT ELEMENT
    # ======================================================

    def insert(self, key):

        # Check whether the key already exists.

        found = self.search(key)

        if found != -1:

            return found

        # Find an empty or previously deleted slot.

        for i in self.probe(key):

            if self.slots[i] in (
                self.EMPTY,
                self.DELETED
            ):

                # Insert the key.

                self.slots[i] = key

                return i

        # Raise an exception if no slot is available.

        raise OverflowError("Hash table is full")


    # ======================================================
    # PART 19: DELETE ELEMENT
    # ======================================================

    def delete(self, key):

        # Find the position of the key.

        i = self.search(key)

        # If the key exists, mark it as deleted.
        #
        # Do not replace it with None.
        #
        # Doing so would break the probing chain
        # and cause incorrect search results.

        if i != -1:

            self.slots[i] = self.DELETED

        # Return True if deletion succeeded.

        return i != -1


# ==========================================================
# PART 20: DEMONSTRATE MIN HEAP AND MAX HEAP
# ==========================================================

values = [35, 12, 48, 7, 29, 3, 18]

print("--- Heaps ---")

print("Input:", values)

# Execute the same operations for both heap types.

for is_min, name in (
    (True, "Min"),
    (False, "Max")
):

    # Create the heap.

    h = Heap(is_min)

    # Insert all sample values.

    for v in values:

        h.insert(v)

    # Display the internal heap representation.

    print(f"{name} heap array :", h.a)

    # Remove and display the root.

    print("Extracted root :", h.extract())

    # Display the heap after root extraction.

    print("Heap after that :", h.a)

    # Extract all remaining elements.
    #
    # Min heap produces ascending order.
    # Max heap produces descending order.

    rest = [
        h.extract()
        for _ in range(len(h.a))
    ]

    print("Remaining order :", rest)


# ==========================================================
# PART 21: COMPARE HASH FUNCTIONS
# ==========================================================

print("\n--- Hash functions (table size 11) ---")

# Display column headings.

print(
    f"{'Key':>8}"
    f"{'Division':>10}"
    f"{'MidSquare':>11}"
    f"{'Folding':>9}"
)

# Apply all three hash functions
# to the same set of keys.

for key in (1234, 5678, 9012, 4321):

    print(
        f"{key:>8}"
        f"{hash_division(key, 11):>10}"
        f"{hash_mid_square(key, 11):>11}"
        f"{hash_folding(key, 11):>9}"
    )


# ==========================================================
# PART 22: DEMONSTRATE CHAINING
# ==========================================================

print("\n--- Hash table with chaining (size 7) ---")

# Create a hash table.

t = ChainingHashTable()

# Insert student roll numbers and names.
#
# Roll number represents the key.
# Student name represents the value.

for roll, name in (
    (101, "Amit"),
    (108, "Neha"),
    (115, "Karan"),
    (103, "Pooja")
):

    t.put(roll, name)

# Display all buckets.

t.show()

# Search for student roll number 108.

print("Get 108     :", t.get(108))

# Remove the student record.

print("Remove 108 :", t.remove(108))

# Search again after deletion.

print("Get 108     :", t.get(108))


# ==========================================================
# PART 23: DEMONSTRATE LINEAR PROBING
# ==========================================================

print("\n--- Hash table with linear probing (size 11) ---")

# Create a linear probing hash table.

lp = LinearProbingTable()

# Insert keys and display their original
# hash indexes and final storage positions.

for key in (22, 33, 44, 15, 26):

    print(
        f"Insert {key}: home = {key % 11}, "
        f"placed at {lp.insert(key)}"
    )

# Display all table positions.

print("Slots     :", lp.slots)

# Delete the key 33.

lp.delete(33)

print("Delete 33 :", lp.slots)

# Search for key 44 after deleting key 33.
#
# The deleted marker ensures that the search
# continues beyond the deleted position.

print("Search 44 : index", lp.search(44))


# ==========================================================
# END OF ASSIGNMENT 10
# ==========================================================
