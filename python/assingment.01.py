
# ==========================================================
# Assignment 1: Class Test Marks Analyser
# ==========================================================

# AIM:
# To analyse student marks using dictionaries, conditional
# statements, loops and dictionary comprehension.


# ==========================================================
# SOFTWARE AND INSTALLATION REQUIREMENTS
# ==========================================================

# Step 1: Install Python 3.
# Download Python from:
# https://www.python.org/downloads/
#
# During Windows installation, select "Add Python to PATH"
# if the installer provides this option.

# Step 2: Install Visual Studio Code.
# Download VS Code from:
# https://code.visualstudio.com/

# Step 3: Install the Python extension in VS Code.
# Open VS Code.
# Press Ctrl + Shift + X.
# Search for "Python".
# Install the extension published by Microsoft.

# Step 4: Verify Python installation.
# Open the terminal and execute:
# python --version

# Step 5: Required libraries and packages.
# No external libraries or packages are required.
# This program uses built-in Python features.


# ==========================================================
# HOW TO RUN THIS PROGRAM
# ==========================================================

# Step 1: Create a folder named Python_Assignments.
# Step 2: Inside it, create a folder named Assignment_01.
# Step 3: Open Assignment_01 in VS Code.
# Step 4: Create a file named assignment_1.py.
# Step 5: Copy this entire code into the file.
# Step 6: Save the file using Ctrl + S.
# Step 7: Open the terminal using Ctrl + `.
# Step 8: Execute the following command:
#
# python assignment_1.py
#
# Step 9: Enter a student name when the program asks.
# Example: meera
#
# Step 10: Press Enter to see the result.
#
# Note: If the python command does not work on Windows,
# try the following command:
# py assignment_1.py


# ==========================================================
# PROGRAM STARTS HERE
# ==========================================================

# Create a dictionary containing student names and marks.
# The student name is the key.
# The student's marks are the value.

marks = {
    "Asha": 78,
    "Rohan": 34,
    "Meera": 91,
    "Kunal": 56,
    "Sneha": 45,
    "Vikram": 39
}


# ----------------------------------------------------------
# PART A: Calculate the grade of every student
# ----------------------------------------------------------

# Print the column headings.
print("Name Marks Grade")

# The items() method returns both the key and value.
# name stores the student's name.
# m stores the student's marks.

for name, m in marks.items():

    # Marks of 75 or above receive Distinction.
    if m >= 75:
        grade = "Distinction"

    # Marks between 60 and 74 receive First Class.
    elif m >= 60:
        grade = "First Class"

    # Marks between 40 and 59 receive Pass.
    elif m >= 40:
        grade = "Pass"

    # Marks below 40 receive Fail.
    else:
        grade = "Fail"

    # Print the student name, marks and grade.
    # <8 and <6 are used for left-aligned formatting.

    print(f"{name:<8} {m:<6} {grade}")


# ----------------------------------------------------------
# PART B: Find passed students and calculate class average
# ----------------------------------------------------------

# Dictionary comprehension creates a new dictionary.
# Only students with marks greater than or equal to 40
# are included in the new dictionary.

passed = {
    name: m for name, m in marks.items() if m >= 40
}

# Display the dictionary of passed students.
print("Passed:", passed)

# marks.values() returns all student marks.
# sum() calculates the total marks.
# len() returns the total number of students.
# round() rounds the average to 2 decimal places.

print("Class average:",
      round(sum(marks.values()) / len(marks), 2))


# ----------------------------------------------------------
# PART C: Search for a student by name
# ----------------------------------------------------------

# Accept a student name from the keyboard.

target = input("Enter name to search: ")

# Loop through every student name in the dictionary.

for name in marks:

    # lower() converts both names into lowercase.
    # This makes the search case-insensitive.
    # Example: MEERA, Meera and meera are treated equally.

    if name.lower() == target.lower():

        # Display the student name and marks.
        print(f"{name} scored {marks[name]}")

        # Stop the loop after finding the student.
        break

# The loop else block executes only when the loop
# finishes without executing the break statement.

else:
    print(f"{target} is not in the class list")


# ==========================================================
# END OF PROGRAM
# ==========================================================
