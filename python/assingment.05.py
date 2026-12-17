
# ==========================================================
# Assignment 5: Admission Form Validator
# using Regular Expressions
# ==========================================================

# AIM:
# To validate email addresses, passwords and URLs
# and extract student roll numbers using Python's
# regular expression module.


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

# Step 3: Install the Python extension in VS Code.
# Press Ctrl + Shift + X.
# Search for Python.
# Install the extension published by Microsoft.

# Step 4: Verify Python installation.
# Open the terminal and execute:
#
# python --version

# Step 5: Required libraries and packages.
#
# re: Python's built-in regular expression module.
#
# This module is used for pattern matching,
# text searching and input validation.
#
# No external package installation is required.
# Do not execute pip install re.

# NOTE:
# If Python and VS Code are already installed,
# skip the installation steps.


# ==========================================================
# HOW TO RUN THIS PROGRAM
# ==========================================================

# Step 1: Open the Python_Assignments folder.
#
# Step 2: Create a folder named Assignment_05.
#
# Step 3: Open Assignment_05 in VS Code.
#
# Step 4: Create a file named assignment_5.py.
#
# Step 5: Copy this entire code into the file.
#
# Step 6: Save the file using Ctrl + S.
#
# Step 7: Open the terminal using Ctrl + `.
#
# Step 8: Execute the following command:
#
# python assignment_5.py
#
# Alternative command for Windows:
#
# py assignment_5.py
#
# Step 9: Observe the validation results.
#
# No keyboard input is required because the email
# addresses, passwords and URLs are already defined.


# ==========================================================
# PROGRAM STARTS HERE
# ==========================================================


# Import Python's built-in regular expression module.

import re


# ----------------------------------------------------------
# PART A: Define the admission form data
# ----------------------------------------------------------

# List of email addresses to validate.

emails = [
    "asha.patil@amipune.edu.in",
    "rohan@@gmail.com",
    "meera_k@yahoo"
]


# List of passwords to validate.

passwords = [
    "Mca@2025",
    "python123",
    "Ab@1"
]


# List of website URLs to validate.

urls = [
    "https://www.unipune.ac.in",
    "http://amipune.edu.in/mca",
    "www.google"
]


# A sentence containing student roll numbers.

note = "Roll numbers MCA25014 and MCA25127 have submitted the form."


# ----------------------------------------------------------
# PART B: Define the email validation pattern
# ----------------------------------------------------------

# A regular expression is a pattern used to match text.
#
# r before a string represents a raw string.
# Raw strings are commonly used for regular expressions.
#
# Email pattern explanation:
#
# [A-Za-z0-9._]+
# Allows uppercase letters, lowercase letters,
# digits, dots and underscores in the username.
#
# @
# Requires one @ symbol.
#
# [A-Za-z0-9]+
# Allows letters and digits in the domain name.
#
# \.
# Matches an actual dot.
#
# [A-Za-z]{2,}
# Requires at least two letters after the dot.
#
# (\.[A-Za-z]{2,})+
# Requires one or more domain extensions.
#
# Examples:
# .com
# .in
# .edu.in

EMAIL = r"[A-Za-z0-9._]+@[A-Za-z0-9]+(\.[A-Za-z]{2,})+"


# ----------------------------------------------------------
# PART C: Define the URL validation pattern
# ----------------------------------------------------------

# URL pattern explanation:
#
# https?://
# Matches either http:// or https://.
# The question mark makes the letter s optional.
#
# (www\.)?
# Makes www. optional.
#
# [A-Za-z0-9-]+
# Allows letters, digits and hyphens in the domain.
#
# (\.[A-Za-z]{2,})+
# Requires one or more domain extensions.
#
# (/\S*)?
# Allows an optional path beginning with /.
#
# \S matches a non-whitespace character.
#
# Examples:
# https://www.unipune.ac.in
# http://amipune.edu.in/mca

URL = r"https?://(www\.)?[A-Za-z0-9-]+(\.[A-Za-z]{2,})+(/\S*)?"


# ----------------------------------------------------------
# PART D: Create the password validation function
# ----------------------------------------------------------

# A valid password must contain:
#
# 1. At least 8 characters.
# 2. At least one uppercase letter.
# 3. At least one lowercase letter.
# 4. At least one digit.
# 5. At least one special character from @ # $ % &.
#
# re.search() searches for a matching pattern
# anywhere inside a string.

def valid_password(p):

    return (

        # Check whether the password has
        # at least 8 characters.

        len(p) >= 8

        # Check for an uppercase letter.

        and re.search(r"[A-Z]", p)

        # Check for a lowercase letter.

        and re.search(r"[a-z]", p)

        # Check for a digit.
        # \d represents a digit.

        and re.search(r"\d", p)

        # Check for an allowed special character.

        and re.search(r"[@#$%&]", p)
    )


# ----------------------------------------------------------
# PART E: Create a reusable reporting function
# ----------------------------------------------------------

# This function receives three arguments:
#
# title  : Heading of the validation report.
# values : List of values to validate.
# check  : Function used to validate each value.
#
# Using a common function avoids repeating
# the same printing logic for every list.

def report(title, values, check):

    # Print the report heading.

    print(title)

    # Loop through every value in the list.

    for v in values:

        # Call the validation function.
        #
        # If the result is truthy, print Valid.
        # Otherwise, print Invalid.
        #
        # This is a conditional expression.

        print(f" {v} -> {'Valid' if check(v) else 'Invalid'}")


# ----------------------------------------------------------
# PART F: Validate email addresses
# ----------------------------------------------------------

# re.fullmatch() checks whether the entire string
# matches the regular expression.
#
# A lambda function passes each email address
# to re.fullmatch().

report(
    "Email check",
    emails,
    lambda v: re.fullmatch(EMAIL, v)
)


# ----------------------------------------------------------
# PART G: Validate passwords
# ----------------------------------------------------------

# Pass the valid_password function to report().
#
# The report function calls valid_password()
# separately for every password.

report(
    "Password check",
    passwords,
    valid_password
)


# ----------------------------------------------------------
# PART H: Validate website URLs
# ----------------------------------------------------------

# Check whether each complete URL matches
# the URL regular expression.

report(
    "URL check",
    urls,
    lambda v: re.fullmatch(URL, v)
)


# ----------------------------------------------------------
# PART I: Extract student roll numbers
# ----------------------------------------------------------

# re.findall() returns a list of all matching patterns.
#
# Roll number pattern:
#
# MCA   = Fixed letters MCA.
# \d    = A digit.
# {5}   = Exactly five occurrences of the digit pattern.
#
# Example:
# MCA25014
# MCA25127

print(
    "Roll numbers found:",
    re.findall(r"MCA\d{5}", note)
)


# ==========================================================
# END OF PROGRAM
# ==========================================================
