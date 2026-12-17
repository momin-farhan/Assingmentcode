
# ==========================================================
# Assignment 1: Arrays, Lists and String Manipulation
# File: assignment_01.py
# ==========================================================

# AIM:
# To perform array operations, address calculations,
# matrix operations and string manipulation.


# ==========================================================
# SOFTWARE AND INSTALLATION REQUIREMENTS
# ==========================================================

# 1. Install Python 3.
#    Download: https://www.python.org/downloads/
#
# 2. Install Visual Studio Code.
#
# 3. Install the Python extension by Microsoft in VS Code.
#
# 4. No external libraries or packages are required.
#
# 5. Verify Python installation using:
#
#    python --version
#
# 6. Save this file as assignment_01.py.
#
# 7. Open the VS Code terminal and execute:
#
#    python assignment_01.py
#
# 8. The output will appear in the terminal.


# ==========================================================
# PART 1: ARRAY ADDRESS CALCULATION
# ==========================================================

# Calculate the address of an element in a 1-D array.
#
# base = Starting memory address.
# i    = Index of the element.
# size = Memory occupied by each element in bytes.
#
# Formula:
# Address = Base + Index * Element Size

def address_1d(base, i, size):

    return base + i * size


# Calculate the address of an element in a 2-D array.
#
# i    = Row index.
# j    = Column index.
# rows = Total number of rows.
# cols = Total number of columns.
# size = Size of each element in bytes.
#
# Row-major:
# Elements are stored row by row.
#
# Column-major:
# Elements are stored column by column.
#
# Both formulas assume zero-based indexing.

def address_2d(base, i, j, rows, cols, size, order="row"):

    if order == "row":

        # Row-major address calculation.

        return base + (i * cols + j) * size

    # Column-major address calculation.

    return base + (j * rows + i) * size


# ==========================================================
# PART 2: MATRIX OPERATIONS
# ==========================================================

# Add two matrices.
#
# Matrix addition adds elements at matching positions.
#
# Both matrices must have the same dimensions.
#
# Example:
# 1 + 5 = 6
# 2 + 6 = 8

def add_matrix(a, b):

    # Nested list comprehension:
    #
    # i represents the row index.
    # j represents the column index.

    return [
        [a[i][j] + b[i][j] for j in range(len(a[0]))]
        for i in range(len(a))
    ]


# Multiply two matrices.
#
# The number of columns in matrix A must equal
# the number of rows in matrix B.

def multiply_matrix(a, b):

    # Create a result matrix filled with zeros.
    #
    # Result rows = Number of rows in A.
    # Result columns = Number of columns in B.

    result = [[0] * len(b[0]) for _ in range(len(a))]

    # Traverse every row of matrix A.

    for i in range(len(a)):

        # Traverse every column of matrix B.

        for j in range(len(b[0])):

            # Multiply matching row and column elements
            # and add them to the result.

            for k in range(len(b)):

                result[i][j] += a[i][k] * b[k][j]

    return result


# Find the transpose of a matrix.
#
# Transpose converts rows into columns
# and columns into rows.

def transpose(a):

    return [
        [a[i][j] for i in range(len(a))]
        for j in range(len(a[0]))
    ]


# ==========================================================
# PART 3: STRING MANIPULATION
# ==========================================================

# Reverse a string using the two-pointer technique.

def reverse_string(s):

    # Python strings are immutable.
    # Convert the string into a mutable list.

    chars = list(s)

    # Left pointer starts at the first character.
    # Right pointer starts at the last character.

    left, right = 0, len(chars) - 1

    # Continue until both pointers meet or cross.

    while left < right:

        # Swap characters at the two positions.

        chars[left], chars[right] = chars[right], chars[left]

        # Move both pointers towards the centre.

        left, right = left + 1, right - 1

    # Convert the character list back into a string.

    return "".join(chars)


# Check whether a string is a palindrome.
#
# A palindrome reads the same forward and backward.
#
# Examples:
# Madam, Level, Radar.

def is_palindrome(s):

    # Convert characters to lowercase.
    # Ignore spaces and special characters.
    #
    # isalnum() checks whether a character
    # is a letter or a number.

    clean = [c.lower() for c in s if c.isalnum()]

    # [::-1] reverses the list.
    #
    # Compare the original list with its reverse.

    return clean == clean[::-1]


# Count the frequency of each alphabetic character.

def char_frequency(s):

    # Create an empty dictionary.

    freq = {}

    # Convert the string into lowercase and
    # traverse each character.

    for c in s.lower():

        # Ignore spaces, numbers and special characters.

        if c.isalpha():

            # get(c, 0) returns the existing count.
            # If the character does not exist,
            # it returns zero.
            #
            # Increase the character count by one.

            freq[c] = freq.get(c, 0) + 1

    return freq


# ==========================================================
# PART 4: ONE-DIMENSIONAL ARRAY OPERATIONS
# ==========================================================

print("--- 1-D array operations ---")


# Create a list containing student marks.

marks = [72, 85, 64, 90, 58]

print("Original     :", marks)


# INSERTION
#
# insert(index, value) inserts an element
# at the specified index.
#
# Existing elements shift towards the right.

marks.insert(2, 77)

print("Insert 77 at 2:", marks)


# DELETION
#
# pop(index) removes an element at the given index.
#
# Remaining elements shift towards the left.

marks.pop(3)

print("Delete index 3:", marks)


# UPDATING
#
# Replace the value at index 0 with 75.

marks[0] = 75

print("Update index 0:", marks)


# SEARCHING
#
# index() returns the index of the first
# matching element.

print("Index of 90 :", marks.index(90))


# STATISTICS
#
# max() returns the largest value.
# min() returns the smallest value.
# sum() calculates the total.
# len() returns the number of elements.
# round() rounds the result to two decimal places.

print(
    "Max, Min, Avg :",
    max(marks),
    min(marks),
    round(sum(marks) / len(marks), 2)
)


# ==========================================================
# PART 5: EXECUTE ADDRESS CALCULATIONS
# ==========================================================

print("\n--- Address calculation (base 1000, 4 bytes) ---")


# Calculate the address of A[5].
#
# Base address = 1000
# Index = 5
# Element size = 4 bytes
#
# Address = 1000 + (5 * 4)
# Address = 1020

print("1-D A[5]           :", address_1d(1000, 5, 4))


# Calculate the row-major address of A[2][3].
#
# Matrix dimensions = 4 rows and 5 columns.
#
# Address = 1000 + (2 * 5 + 3) * 4
# Address = 1052

print(
    "2-D A[2][3] row-major :",
    address_2d(1000, 2, 3, 4, 5, 4, "row")
)


# Calculate the column-major address of A[2][3].
#
# Address = 1000 + (3 * 4 + 2) * 4
# Address = 1056

print(
    "2-D A[2][3] col-major :",
    address_2d(1000, 2, 3, 4, 5, 4, "column")
)


# ==========================================================
# PART 6: EXECUTE MATRIX OPERATIONS
# ==========================================================

print("\n--- 2-D array operations ---")


# Define two matrices of size 2 x 2.

A = [
    [1, 2],
    [3, 4]
]

B = [
    [5, 6],
    [7, 8]
]


# Perform matrix addition.

print("A + B      :", add_matrix(A, B))


# Perform matrix multiplication.

print("A x B      :", multiply_matrix(A, B))


# Perform matrix transpose.

print("Transpose :", transpose(A))


# ==========================================================
# PART 7: EXECUTE STRING OPERATIONS
# ==========================================================

print("\n--- String manipulation ---")


# Define the input string.

text = "Data Structure"


# Reverse the string.

print("Reverse         :", reverse_string(text))


# Count vowels.
#
# The expression checks each character against
# lowercase and uppercase vowels.
#
# True is treated as 1.
# False is treated as 0.
#
# sum() calculates the total vowel count.

print("Vowel count :", sum(c in "aeiouAEIOU" for c in text))


# Display the frequency of alphabetic characters.

print("Frequency        :", char_frequency(text))


# Check whether the given strings are palindromes.

print("'Madam' palindrome?", is_palindrome("Madam"))

print("'Python' palindrome?", is_palindrome("Python"))


# ==========================================================
# END OF ASSIGNMENT 1
# ==========================================================
