
# ==========================================================
# Assignment 4: Bank Accounts with Inheritance
# and Operator Overloading
# ==========================================================

# AIM:
# To implement a banking system using classes, objects,
# inheritance, method overriding, operator overloading
# and class methods.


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
# No external libraries are required.
# No pip installation is required.
#
# Classes, objects, inheritance and operator overloading
# are built-in Python language features.

# NOTE:
# If Python and VS Code are already installed,
# skip the installation steps.


# ==========================================================
# HOW TO RUN THIS PROGRAM
# ==========================================================

# Step 1: Open the Python_Assignments folder.
#
# Step 2: Create a folder named Assignment_04.
#
# Step 3: Open Assignment_04 in VS Code.
#
# Step 4: Create a file named assignment_4.py.
#
# Step 5: Copy this entire code into the file.
#
# Step 6: Save the file using Ctrl + S.
#
# Step 7: Open the terminal using Ctrl + `.
#
# Step 8: Execute the following command:
#
# python assignment_4.py
#
# Alternative command for Windows:
#
# py assignment_4.py
#
# Step 9: Observe the withdrawal results,
# account balances and total number of accounts.
#
# No keyboard input is required.
# Account details are already defined in the program.


# ==========================================================
# PROGRAM STARTS HERE
# ==========================================================


# ----------------------------------------------------------
# PART A: Create the parent class
# ----------------------------------------------------------

# A class is a blueprint used to create objects.
#
# Account is the parent class containing common
# properties and methods of bank accounts.

class Account:

    # Class attribute shared by all Account objects.
    # It counts the total number of accounts created.

    total_accounts = 0


    # ------------------------------------------------------
    # Constructor
    # ------------------------------------------------------

    # __init__() is automatically called when
    # a new object is created.
    #
    # self represents the current object.
    #
    # acc_no  = Account number
    # holder  = Account holder's name
    # balance = Available account balance

    def __init__(self, acc_no, holder, balance):

        # Store account details inside the object.

        self.acc_no = acc_no
        self.holder = holder
        self.balance = balance

        # Increase the total account count
        # whenever a new account is created.

        Account.total_accounts += 1


    # ------------------------------------------------------
    # Withdrawal method
    # ------------------------------------------------------

    # This method deducts money from the account
    # if sufficient balance is available.

    def withdraw(self, amount):

        # Check whether the requested withdrawal
        # amount exceeds the available balance.

        if amount > self.balance:

            print(f"{self.holder}: Insufficient balance")

        else:

            # Deduct the withdrawal amount
            # from the current balance.

            self.balance -= amount

            # Display the withdrawal result.

            print(
                f"{self.holder}: Withdrawn {amount}, "
                f"balance {self.balance}"
            )


    # ------------------------------------------------------
    # Operator overloading
    # ------------------------------------------------------

    # __add__() defines how the + operator works
    # when used between two Account objects.
    #
    # Example:
    # a1 + s1
    #
    # Python internally calls:
    # a1.__add__(s1)
    #
    # self  = First account
    # other = Second account

    def __add__(self, other):

        # Return the combined balance of both accounts.

        return self.balance + other.balance


    # ------------------------------------------------------
    # String representation
    # ------------------------------------------------------

    # __str__() defines what should be displayed
    # when an object is passed to print().
    #
    # Example:
    # print(a1)

    def __str__(self):

        return f"[{self.acc_no}] {self.holder} : Rs. {self.balance}"


    # ------------------------------------------------------
    # Class method
    # ------------------------------------------------------

    # @classmethod defines a method associated
    # with the class rather than a particular object.
    #
    # cls represents the class.
    #
    # Account.count() returns the total number
    # of accounts created.

    @classmethod
    def count(cls):

        return cls.total_accounts


# ----------------------------------------------------------
# PART B: Create the child class
# ----------------------------------------------------------

# SavingsAccount inherits from the Account class.
#
# Inheritance allows the child class to reuse
# the properties and methods of the parent class.
#
# SavingsAccount inherits:
#
# 1. Constructor
# 2. Account details
# 3. __add__() method
# 4. __str__() method
# 5. count() method

class SavingsAccount(Account):

    # A savings account must maintain
    # a minimum balance of Rs. 1000.

    MIN_BALANCE = 1000


    # ------------------------------------------------------
    # Method overriding
    # ------------------------------------------------------

    # The child class defines its own withdraw() method.
    #
    # This replaces the inherited withdrawal behaviour
    # for SavingsAccount objects.

    def withdraw(self, amount):

        # Calculate the balance after withdrawal.
        #
        # If the remaining balance would fall below
        # Rs. 1000, reject the withdrawal.

        if self.balance - amount < SavingsAccount.MIN_BALANCE:

            print(
                f"{self.holder}: Rejected, "
                "minimum balance Rs. 1000 required"
            )

        else:

            # super() accesses the parent class.
            #
            # Reuse the withdrawal method from Account
            # instead of writing the same logic again.

            super().withdraw(amount)


# ----------------------------------------------------------
# PART C: Create account objects
# ----------------------------------------------------------

# Create a normal bank account.
#
# Account number: 101
# Account holder: Asha
# Initial balance: Rs. 5000

a1 = Account(101, "Asha", 5000)


# Create a savings account.
#
# Account number: 102
# Account holder: Rohan
# Initial balance: Rs. 3000

s1 = SavingsAccount(102, "Rohan", 3000)


# ----------------------------------------------------------
# PART D: Perform withdrawal operations
# ----------------------------------------------------------

# Withdraw Rs. 2000 from Asha's account.
#
# Initial balance = 5000
# Withdrawal      = 2000
# Final balance   = 3000

a1.withdraw(2000)


# Attempt to withdraw Rs. 2500 from Rohan's account.
#
# Initial balance   = 3000
# Requested amount  = 2500
# Remaining balance = 500
#
# The transaction is rejected because the remaining
# balance would be below Rs. 1000.

s1.withdraw(2500)


# Withdraw Rs. 1500 from Rohan's account.
#
# Initial balance = 3000
# Withdrawal      = 1500
# Final balance   = 1500
#
# The transaction is successful.

s1.withdraw(1500)


# ----------------------------------------------------------
# PART E: Display account information
# ----------------------------------------------------------

# print() automatically calls the __str__() method.

print(a1)

print(s1)


# ----------------------------------------------------------
# PART F: Calculate combined balance
# ----------------------------------------------------------

# The + operator automatically calls __add__().
#
# Asha's balance  = 3000
# Rohan's balance = 1500
# Combined balance = 4500

print("Combined balance:", a1 + s1)


# ----------------------------------------------------------
# PART G: Display total accounts
# ----------------------------------------------------------

# Call the class method to display
# the total number of accounts created.

print("Total accounts:", Account.count())


# ==========================================================
# END OF PROGRAM
# ==========================================================
