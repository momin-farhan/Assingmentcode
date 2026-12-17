
# ==========================================================
# Assignment 3: Library Fine Module with Exception Handling
# File Name: main.py
# ==========================================================

# AIM:
# To accept library issue and return dates, calculate
# the fine and handle errors using exception handling.


# ==========================================================
# REQUIRED LIBRARIES AND MODULES
# ==========================================================

# library_fine:
# A user-defined Python module created in the previous file.
#
# No external packages are required.
# Do not execute pip install library_fine.
#
# Python imports library_fine.py from the same folder.


# ==========================================================
# HOW TO RUN THIS PROGRAM
# ==========================================================

# Step 1: Ensure Python and VS Code are installed.
#
# Step 2: Open the Assignment_03 folder in VS Code.
#
# Step 3: Verify that both files exist:
#
# library_fine.py
# main.py
#
# Step 4: Save both files using Ctrl + S.
#
# Step 5: Open the VS Code terminal using Ctrl + `.
#
# Step 6: Execute the following command:
#
# python main.py
#
# Alternative command for Windows:
#
# py main.py
#
# Step 7: Enter the issue date.
#
# Example: 01-11-2025
#
# Step 8: Enter the return date.
#
# Example: 12-11-2025
#
# Step 9: Press Enter to display the result.
#
# Step 10: Run the program again with different dates
# to test all exception handling conditions.


# ==========================================================
# PROGRAM STARTS HERE
# ==========================================================


# Import the user-defined library_fine module.
#
# "as lf" creates a shorter name for the module.
#
# Instead of writing:
# library_fine.calculate_fine()
#
# We write:
# lf.calculate_fine()

import library_fine as lf


# ----------------------------------------------------------
# PART A: Accept input from the user
# ----------------------------------------------------------

# Read the issue date from the keyboard.

issue = input("Issue date (DD-MM-YYYY): ")

# Read the return date from the keyboard.

ret = input("Return date (DD-MM-YYYY): ")


# ----------------------------------------------------------
# PART B: Exception handling
# ----------------------------------------------------------

# The try block contains code that might raise an error.

try:

    # Call the calculate_fine() function from
    # the library_fine module.
    #
    # The function returns three values.
    #
    # due  = Due date
    # late = Number of late days
    # fine = Total fine amount

    due, late, fine = lf.calculate_fine(issue, ret)


# Handle invalid date formats and invalid calendar dates.
#
# Example:
# 2025/11/01
# 31-02-2025

except ValueError:

    print("Error: Date must be in DD-MM-YYYY format")


# Handle the user-defined exception.
#
# This block executes when the return date
# is earlier than the issue date.
#
# The variable e stores the exception message.

except lf.InvalidReturnDateError as e:

    print("Error:", e)


# The else block executes only when no exception
# occurs inside the try block.

else:

    print("Due date:", due)

    print("Days late:", late)

    print("Fine: Rs.", fine)


# The finally block always executes,
# whether an exception occurs or not.

finally:

    print("Transaction closed.")


# ==========================================================
# END OF main.py
# ==========================================================
