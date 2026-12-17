
# ==========================================================
# Assignment 2: Sparse Matrices
# File: assignment_02.py
# ==========================================================

# AIM:
# To implement sparse matrix representation,
# fast transpose, addition and storage comparison.


# ==========================================================
# SOFTWARE AND INSTALLATION REQUIREMENTS
# ==========================================================

# 1. Install Python 3.
#
#    https://www.python.org/downloads/
#
# 2. Install Visual Studio Code.
#
# 3. Install the Python extension by Microsoft.
#
# 4. No external libraries or packages are required.
#
# 5. Verify Python installation:
#
#    python --version
#
# 6. Create a file named assignment_02.py.
#
# 7. Copy this program into the file.
#
# 8. Save the file using Ctrl + S.
#
# 9. Open the VS Code terminal and execute:
#
#    python assignment_02.py
#
# 10. No keyboard input is required.
#     The program uses predefined matrices.


# ==========================================================
# PART 1: CONVERT NORMAL MATRIX TO SPARSE MATRIX
# ==========================================================

# A sparse matrix contains mostly zero elements.
#
# Instead of storing every element, we store only
# the non-zero elements using triplets.
#
# Triplet format:
#
# (row index, column index, value)
#
# The first triplet is a header containing:
#
# (total rows, total columns, non-zero count)

def to_sparse(matrix):

    """Triplet form: row 0 is (rows, cols, non-zero count)."""

    # Calculate the number of rows and columns.

    rows, cols = len(matrix), len(matrix[0])

    # Traverse every element of the matrix.
    #
    # Store only elements whose value is not zero.
    #
    # i represents the row index.
    # j represents the column index.

    terms = [
        (i, j, matrix[i][j])
        for i in range(rows)
        for j in range(cols)
        if matrix[i][j] != 0
    ]

    # Add the header before the non-zero elements.
    #
    # len(terms) gives the total number
    # of non-zero elements.

    return [(rows, cols, len(terms))] + terms


# ==========================================================
# PART 2: CONVERT SPARSE MATRIX TO NORMAL MATRIX
# ==========================================================

def to_dense(s):

    # Extract the matrix dimensions from the header.
    #
    # The underscore ignores the non-zero count.

    rows, cols, _ = s[0]

    # Create a normal matrix filled with zeros.

    matrix = [[0] * cols for _ in range(rows)]

    # Skip the header using s[1:].
    #
    # i = Row index
    # j = Column index
    # v = Non-zero value

    for i, j, v in s[1:]:

        # Restore each non-zero value to its
        # original position.

        matrix[i][j] = v

    return matrix


# ==========================================================
# PART 3: FAST TRANSPOSE OF SPARSE MATRIX
# ==========================================================

# Transpose interchanges rows and columns.
#
# Original triplet:
# (row, column, value)
#
# Transposed triplet:
# (column, row, value)
#
# Fast transpose calculates the correct position
# of each element without repeatedly scanning
# the complete sparse matrix.

def fast_transpose(s):

    # Extract the header information.
    #
    # n represents the number of non-zero elements.

    rows, cols, n = s[0]

    # Create a list to count non-zero elements
    # in each original column.

    count = [0] * cols

    # Count the number of non-zero elements
    # belonging to each column.

    for _, c, _ in s[1:]:

        count[c] += 1

    # Create a list containing the starting position
    # of each transposed row.
    #
    # Position 0 is reserved for the header.

    start = [1] * cols

    # Calculate starting positions using
    # the previous column's element count.

    for c in range(1, cols):

        start[c] = start[c - 1] + count[c - 1]

    # Create the result sparse matrix.
    #
    # Original rows become columns.
    # Original columns become rows.
    #
    # Reserve n positions for non-zero elements.

    result = [(cols, rows, n)] + [None] * n

    # Traverse every non-zero element.

    for r, c, v in s[1:]:

        # Swap the row and column indexes.
        #
        # Place the element directly at its
        # calculated position.

        result[start[c]] = (c, r, v)

        # Move the starting position forward
        # for the next element in this column.

        start[c] += 1

    return result


# ==========================================================
# PART 4: ADD TWO SPARSE MATRICES
# ==========================================================

# Sparse matrix addition uses a merging technique.
#
# Both matrices must have the same dimensions.
#
# The non-zero elements must be sorted
# by row index and then column index.

def add_sparse(a, b):

    # Compare the dimensions of both matrices.
    #
    # a[0][:2] returns the rows and columns
    # from the header of matrix A.

    if a[0][:2] != b[0][:2]:

        raise ValueError("Matrix dimensions must match")

    # Start at index 1 because index 0
    # contains the header.
    #
    # i points to matrix A.
    # j points to matrix B.

    i, j, result = 1, 1, []

    # Continue until one matrix has no
    # remaining non-zero elements.

    while i < len(a) and j < len(b):

        # CASE 1:
        #
        # Matrix A's current position comes first.
        #
        # Copy the element from matrix A.

        if a[i][:2] < b[j][:2]:

            result.append(a[i])

            i += 1

        # CASE 2:
        #
        # Matrix B's current position comes first.
        #
        # Copy the element from matrix B.

        elif a[i][:2] > b[j][:2]:

            result.append(b[j])

            j += 1

        # CASE 3:
        #
        # Both elements have the same row
        # and column indexes.
        #
        # Add their values.

        else:

            total = a[i][2] + b[j][2]

            # Store the result only if it is non-zero.
            #
            # Example:
            # 3 + (-3) = 0
            #
            # Zero values are not stored
            # in sparse representation.

            if total != 0:

                result.append(
                    (a[i][0], a[i][1], total)
                )

            # Move both pointers forward.

            i, j = i + 1, j + 1

    # Copy any remaining non-zero elements
    # from either matrix.

    result += a[i:] + b[j:]

    # Generate a new header containing
    # the dimensions and final non-zero count.

    return [
        (a[0][0], a[0][1], len(result))
    ] + result


# ==========================================================
# PART 5: DISPLAY SPARSE MATRIX
# ==========================================================

def show(title, s):

    # Display the operation title.

    print(title)

    # Display column headings.

    print(" Row Col Value")

    # Traverse every triplet, including the header.

    for r, c, v in s:

        # >3 and >5 align values to the right
        # within the specified character width.

        print(f" {r:>3} {c:>3} {v:>5}")


# ==========================================================
# PART 6: DEFINE SAMPLE MATRICES
# ==========================================================

# Both matrices contain 4 rows and 4 columns.
#
# Total elements in each matrix = 16.

A = [
    [0, 0, 3, 0],
    [5, 0, 0, 0],
    [0, 0, 0, 7],
    [0, 2, 0, 0]
]

B = [
    [1, 0, -3, 0],
    [0, 0, 0, 0],
    [0, 4, 0, 1],
    [0, 0, 0, 6]
]


# ==========================================================
# PART 7: CONVERT MATRICES TO SPARSE REPRESENTATION
# ==========================================================

# Convert both normal matrices into triplet form.

sa, sb = to_sparse(A), to_sparse(B)

# Display the sparse representation of matrix A.

show("Sparse form of A (first line = header)", sa)


# ==========================================================
# PART 8: PERFORM FAST TRANSPOSE
# ==========================================================

# Transpose matrix A directly in sparse form.

show("\nFast transpose of A", fast_transpose(sa))


# ==========================================================
# PART 9: ADD SPARSE MATRICES
# ==========================================================

# Add sparse matrix A and sparse matrix B.

total = add_sparse(sa, sb)

# Display the result in sparse representation.

show("\nSparse A + B", total)


# ==========================================================
# PART 10: CONVERT RESULT TO NORMAL MATRIX
# ==========================================================

print("\nA + B as normal matrix:")

# Convert the sparse result back into
# a normal two-dimensional matrix.

for row in to_dense(total):

    print(" ", row)


# ==========================================================
# PART 11: CALCULATE SPARSITY
# ==========================================================

# Sparsity represents the proportion of zero
# elements in a matrix.
#
# Formula:
#
# Sparsity = Number of zeros / Total elements
#
# Percentage = Sparsity * 100

# Count zero elements in every row of matrix A.

zeros = sum(row.count(0) for row in A)

# Matrix A contains 12 zeros and 16 total elements.
#
# .0% displays the result as a percentage
# without decimal places.

print(f"\nSparsity of A: {zeros}/16 = {zeros / 16:.0%}")


# ==========================================================
# PART 12: COMPARE STORAGE REQUIREMENTS
# ==========================================================

# Dense matrix:
#
# 4 rows * 4 columns = 16 stored values.
#
# Sparse matrix:
#
# 4 non-zero triplets + 1 header triplet.
#
# Each triplet contains 3 values.
#
# Total stored values = 5 * 3 = 15.

print("Stored values: dense =", 16, ", triplet =", len(sa) * 3)


# ==========================================================
# END OF ASSIGNMENT 2
# ==========================================================
