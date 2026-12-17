
# ==========================================================
# Assignment 2: Shop Bill with Decorator, Generator and Lambda
# ==========================================================

# AIM:
# To generate a shopping bill using Python decorators,
# generator functions and lambda functions.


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
# Search for "Python".
# Install the extension published by Microsoft.

# Step 4: Verify Python installation.
# Open the terminal and execute:
#
# python --version

# Step 5: Required libraries and packages.
# No external libraries or packages are required.
# Decorators, generators and lambda functions are
# built-in Python language features.

# NOTE:
# If you have completed Assignment 1, you do not
# need to install Python or VS Code again.


# ==========================================================
# HOW TO RUN THIS PROGRAM
# ==========================================================

# Step 1: Open your Python_Assignments folder.
# Step 2: Create a folder named Assignment_02.
# Step 3: Open Assignment_02 in VS Code.
# Step 4: Create a file named assignment_2.py.
# Step 5: Copy this entire code into the file.
# Step 6: Save the file using Ctrl + S.
# Step 7: Open the terminal using Ctrl + `.
# Step 8: Execute the following command:
#
# python assignment_2.py
#
# Alternative command for Windows:
#
# py assignment_2.py
#
# Step 9: The shopping bill will appear in the terminal.
#
# No keyboard input is required because the shopping
# cart data is already defined inside the program.


# ==========================================================
# PROGRAM STARTS HERE
# ==========================================================


# Create a shopping cart using a list of tuples.
#
# Each tuple contains three values:
# (Item name, Unit price, Quantity)
#
# Example:
# ("Notebook", 45.0, 4)
# One notebook costs Rs. 45 and the customer buys 4.

cart = [
    ("Notebook", 45.0, 4),
    ("Pen", 10.0, 10),
    ("Calculator", 550.0, 1)
]


# ----------------------------------------------------------
# PART A: Decorator function
# ----------------------------------------------------------

# A decorator adds extra functionality to an existing
# function without changing its original implementation.
#
# Here, the decorator adds a shop header and footer
# around the shopping bill.

def bill_border(func):

    # The wrapper function executes before and after
    # the original function.
    #
    # *args accepts positional arguments.
    # **kwargs accepts keyword arguments.

    def wrapper(*args, **kwargs):

        # Print the shop header.
        # "=" * 36 creates a line of 36 equal signs.

        print("=" * 36)

        # center(36) places the shop name in the centre.
        print("AMI STUDENT STORE".center(36))

        print("=" * 36)

        # Execute the original function and store
        # its returned value.

        result = func(*args, **kwargs)

        # Print the closing border.
        print("=" * 36)

        # Return the original function's result.
        return result

    # Return the wrapper function.
    return wrapper


# ----------------------------------------------------------
# PART B: Generator function
# ----------------------------------------------------------

# A generator produces values one at a time using yield.
#
# Unlike returning all results together, yield produces
# one result and pauses until the next result is requested.

def line_items(items):

    # Unpack each tuple into item, price and quantity.

    for item, price, qty in items:

        # Calculate the amount:
        # Amount = Unit price * Quantity
        #
        # Example:
        # Notebook = 45 * 4 = 180

        yield item, qty, price * qty


# ----------------------------------------------------------
# PART C: Lambda function
# ----------------------------------------------------------

# A lambda is a small anonymous function.
#
# GST is calculated at 18 percent.
# round() rounds the result to two decimal places.
#
# Example:
# GST on Rs. 100 = 100 * 0.18 = Rs. 18

gst = lambda amount: round(amount * 0.18, 2)


# ----------------------------------------------------------
# PART D: Generate and print the shopping bill
# ----------------------------------------------------------

# Apply the bill_border decorator to print_bill().
#
# Whenever print_bill() is called, the decorator
# automatically prints the header and footer.

@bill_border
def print_bill(items):

    # Initialize the subtotal to zero.
    subtotal = 0

    # Retrieve one bill item at a time from the generator.

    for item, qty, amount in line_items(items):

        # Display item name, quantity and amount.
        #
        # <14   : Left-align within 14 characters.
        # >6    : Right-align within 6 characters.
        # >16.2f: Right-align within 16 characters
        #         and display 2 decimal places.

        print(f"{item:<14}{qty:>6}{amount:>16.2f}")

        # Add the current item's amount to the subtotal.

        subtotal += amount

    # Calculate GST using the lambda function.

    tax = gst(subtotal)

    # Print a separator line.

    print("-" * 36)

    # Display subtotal.

    print(f"{'Subtotal':<20}{subtotal:>16.2f}")

    # Display GST.

    print(f"{'GST (18%)':<20}{tax:>16.2f}")

    # Display the final amount, including GST.

    print(f"{'Total':<20}{subtotal + tax:>16.2f}")

    # Return the final bill amount.

    return subtotal + tax


# ----------------------------------------------------------
# PART E: Main program
# ----------------------------------------------------------

# Call the decorated print_bill() function.
# Pass the shopping cart as an argument.
# Store the returned bill amount in the total variable.

total = print_bill(cart)

# Display the final amount to collect from the customer.

print("Amount to collect: Rs.", total)


# ==========================================================
# END OF PROGRAM
# ==========================================================
