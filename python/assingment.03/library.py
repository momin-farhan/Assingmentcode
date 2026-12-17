
# ==========================================================
# Assignment 3: Library Fine Module with Exception Handling
# File Name: library_fine.py
# ==========================================================

# AIM:
# To calculate library fines using a user-defined module,
# date calculations and custom exception handling.


# ==========================================================
# SOFTWARE AND INSTALLATION REQUIREMENTS
# ==========================================================

# Step 1: Install Python 3.
# Download from:
# https://www.python.org/downloads/
#
# During Windows installation, select "Add Python to PATH"
# if the installer provides this option.

# Step 2: Install Visual Studio Code.
# Download from:
# https://code.visualstudio.com/

# Step 3: Install the Python extension by Microsoft
# from the VS Code Extensions section.

# Step 4: Verify Python installation.
# Open the terminal and execute:
#
# python --version

# Step 5: Required libraries.
#
# datetime  : Used to work with dates.
# timedelta : Used to add or subtract days.
#
# Both are available in Python's built-in datetime module.
# No pip installation is required.

# NOTE:
# If Python and VS Code are already installed,
# skip the installation steps.


# ==========================================================
# FILE SETUP AND EXECUTION INSTRUCTIONS
# ==========================================================

# Step 1: Create a folder named Assignment_03.
# Step 2: Open this folder in VS Code.
# Step 3: Create two files:
#
# library_fine.py
# main.py
#
# Step 4: Copy this code into library_fine.py.
# Step 5: Copy the second program into main.py.
# Step 6: Save both files using Ctrl + S.
#
# IMPORTANT:
# Both files must be inside the same folder.
#
# Do not run library_fine.py directly.
# This file contains reusable functions and classes.
#
# Run main.py to execute the complete assignment:
#
# python main.py


# ==========================================================
# PROGRAM STARTS HERE
# ==========================================================


# Import datetime and timedelta from the datetime module.

from datetime import datetime, timedelta


# ----------------------------------------------------------
# PART A: Define constants
# ----------------------------------------------------------

# A library book is issued for 7 days.

LOAN_DAYS = 7

# The fine is Rs. 5 for every late day.

FINE_PER_DAY = 5


# ----------------------------------------------------------
# PART B: Create a user-defined exception
# ----------------------------------------------------------

# A custom exception is used to represent a specific error.
#
# InvalidReturnDateError inherits from Python's
# built-in Exception class.
#
# This exception is raised when the return date
# is earlier than the issue date.

class InvalidReturnDateError(Exception):
    """Raised when the return date is earlier than the issue date."""


# ----------------------------------------------------------
# PART C: Create a function to calculate the fine
# ----------------------------------------------------------

def calculate_fine(issue_text, return_text):

    # Convert the issue date from a string
    # into a datetime object.
    #
    # %d = Day
    # %m = Month
    # %Y = Four-digit year
    #
    # Example: 01-11-2025
    #
    # strptime() raises ValueError when the input
    # cannot be parsed using the specified date format.

    issue = datetime.strptime(issue_text, "%d-%m-%Y")

    # Convert the return date into a datetime object.

    returned = datetime.strptime(return_text, "%d-%m-%Y")


    # Check whether the return date is earlier
    # than the issue date.
    #
    # If it is earlier, raise the custom exception.

    if returned < issue:
        raise InvalidReturnDateError(
            "Return date cannot be before issue date"
        )


    # Calculate the due date by adding 7 days
    # to the issue date.
    #
    # Example:
    # Issue date = 01-11-2025
    # Due date   = 08-11-2025

    due = issue + timedelta(days=LOAN_DAYS)


    # Calculate the number of late days.
    #
    # returned - due gives the difference between dates.
    # .days extracts the number of days.
    #
    # max() prevents negative late days.
    #
    # Example:
    # Returned 4 days late: max(4, 0) = 4
    # Returned 3 days early: max(-3, 0) = 0

    late_days = max((returned - due).days, 0)


    # Return three values:
    #
    # 1. Due date in DD-MM-YYYY format.
    # 2. Number of late days.
    # 3. Total fine.
    #
    # strftime() converts a datetime object into a string.
    #
    # Fine = Late days * Fine per day

    return (
        due.strftime("%d-%m-%Y"),
        late_days,
        late_days * FINE_PER_DAY
    )


# ==========================================================
# END OF library_fine.py
# ==========================================================
