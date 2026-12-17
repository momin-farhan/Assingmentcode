
# ==========================================================
# Assignment 8: Library Catalogue Queries
# with Cursors and Error Handling
# ==========================================================

# AIM:
# To perform MongoDB filtering, projection, sorting,
# pagination and exception handling using PyMongo.


# ==========================================================
# STEP 1: INSTALL PYTHON
# ==========================================================

# Download Python 3 from:
# https://www.python.org/downloads/
#
# During Windows installation, select "Add Python to PATH"
# if the installer provides this option.
#
# Verify the installation:
#
# python --version
#
# Skip this step if Python is already installed.


# ==========================================================
# STEP 2: INSTALL VISUAL STUDIO CODE
# ==========================================================

# Download VS Code from:
# https://code.visualstudio.com/
#
# Open VS Code.
# Press Ctrl + Shift + X.
# Search for the Python extension.
# Install the extension published by Microsoft.


# ==========================================================
# STEP 3: INSTALL MONGODB COMMUNITY SERVER
# ==========================================================

# Download MongoDB Community Server from:
#
# https://www.mongodb.com/try/download/community
#
# Select Windows and the MSI package.
#
# Run the installer.
# Select Complete installation.
# Enable Install MongoD as a Service.
# Complete the installation.
#
# MongoDB Compass is optional.
#
# If MongoDB was installed during Assignment 7,
# skip this installation step.


# ==========================================================
# STEP 4: INSTALL PYMONGO
# ==========================================================

# Open the VS Code terminal.
#
# Execute:
#
# python -m pip install pymongo
#
# Verify the installation:
#
# python -m pip show pymongo
#
# If PyMongo is already installed in your current
# Python environment, skip this step.


# ==========================================================
# STEP 5: START MONGODB SERVER
# ==========================================================

# Press Windows + R.
#
# Type:
#
# services.msc
#
# Press Enter.
#
# Find the MongoDB service.
# Ensure its status is Running.
#
# Alternatively, open Command Prompt as Administrator
# and execute:
#
# net start MongoDB
#
# MongoDB runs on port 27017 by default.
#
# MongoDB Compass connection string:
#
# mongodb://localhost:27017/


# ==========================================================
# STEP 6: CREATE THE ASSIGNMENT FILE
# ==========================================================

# 1. Open the Python_Assignments folder.
#
# 2. Create a folder named Assignment_08.
#
# 3. Open Assignment_08 in VS Code.
#
# 4. Create a file named assignment_8.py.
#
# 5. Copy this entire program into the file.
#
# 6. Save the file using Ctrl + S.


# ==========================================================
# STEP 7: RUN THE PROGRAM
# ==========================================================

# Open the VS Code terminal using Ctrl + `.
#
# Execute:
#
# python assignment_8.py
#
# Alternative Windows command:
#
# py assignment_8.py
#
# No keyboard input is required.
#
# TEST CASE 1:
# Run the program with MongoDB Server running.
#
# TEST CASE 2:
# Stop your local practice MongoDB service
# and run the program again.
#
# Expected error:
# Error: Cannot connect to MongoDB server
#
# Restart MongoDB after completing the second test.
#
# WARNING:
# This program deletes all existing documents from
# the mca_lab.books collection before inserting data.
#
# Use only a dedicated practice database.


# ==========================================================
# PROGRAM STARTS HERE
# ==========================================================


# ----------------------------------------------------------
# PART A: Import required libraries
# ----------------------------------------------------------

# MongoClient:
# Connects Python with the MongoDB server.
#
# ASCENDING:
# Sorts values in ascending order.
#
# DESCENDING:
# Sorts values in descending order.

from pymongo import MongoClient, ASCENDING, DESCENDING


# ConnectionFailure:
# Handles database connection-related errors.
#
# DuplicateKeyError:
# Handles attempts to insert duplicate unique keys.

from pymongo.errors import ConnectionFailure, DuplicateKeyError


# ----------------------------------------------------------
# PART B: Define the library catalogue
# ----------------------------------------------------------

# Each dictionary represents one book document.
#
# _id    = Unique book identification number.
# title  = Name of the book.
# price  = Price of the book.
# copies = Number of available copies.
#
# Unlike Assignment 7, we manually provide
# the unique _id for each document.

catalogue = [

    {
        "_id": "B101",
        "title": "Core Python",
        "price": 550,
        "copies": 6
    },

    {
        "_id": "B102",
        "title": "Django Basics",
        "price": 480,
        "copies": 2
    },

    {
        "_id": "B103",
        "title": "MongoDB in Practice",
        "price": 620,
        "copies": 3
    },

    {
        "_id": "B104",
        "title": "Data Structures",
        "price": 390,
        "copies": 8
    },

    {
        "_id": "B105",
        "title": "Operating Systems",
        "price": 710,
        "copies": 1
    },

    {
        "_id": "B106",
        "title": "Computer Networks",
        "price": 350,
        "copies": 4
    }

]


# ----------------------------------------------------------
# PART C: Connect to MongoDB with exception handling
# ----------------------------------------------------------

# The try block contains database operations
# that might raise a connection-related exception.

try:

    # Create a MongoDB client.
    #
    # serverSelectionTimeoutMS=3000
    #
    # Limits the server selection wait to approximately
    # 3000 milliseconds, which is 3 seconds.
    #
    # If no suitable server is available, PyMongo
    # raises a server selection timeout exception.

    client = MongoClient(
        "mongodb://localhost:27017/",
        serverSelectionTimeoutMS=3000
    )


    # Select the database and collection.
    #
    # Database name: mca_lab
    # Collection name: books

    books = client["mca_lab"]["books"]


    # Delete all existing book documents.
    #
    # An empty dictionary matches every document.
    #
    # This ensures the same initial data
    # every time the assignment runs.

    books.delete_many({})


    # Insert all six books into the collection.

    books.insert_many(catalogue)


    # ------------------------------------------------------
    # PART D: Filtering, projection and sorting
    # ------------------------------------------------------

    print("Books above Rs. 400:")


    # FILTER:
    #
    # {"price": {"$gt": 400}}
    #
    # $gt means greater than.
    #
    # Only books costing more than Rs. 400
    # will be selected.
    #
    # PROJECTION:
    #
    # {"_id": 0, "title": 1, "price": 1}
    #
    # 0 means exclude the field.
    # 1 means include the field.
    #
    # Therefore:
    # _id   = Excluded
    # title = Included
    # price = Included
    # copies = Excluded
    #
    # find() returns a cursor that allows us
    # to iterate through matching documents.

    cursor = books.find(
        {"price": {"$gt": 400}},
        {"_id": 0, "title": 1, "price": 1}
    )


    # Sort the selected books by price.
    #
    # DESCENDING means highest price first.
    #
    # The formatting expression <20 aligns
    # the book title to the left in a 20-character field.

    for b in cursor.sort("price", DESCENDING):

        print(f" {b['title']:<20} {b['price']}")


    # ------------------------------------------------------
    # PART E: Pagination using skip() and limit()
    # ------------------------------------------------------

    print("Page 2 (sorted by title):")


    # Pagination divides records into smaller pages.
    #
    # Total books = 6
    # Books per page = 2
    # Total pages = 3
    #
    # find():
    # Retrieves all book documents.
    #
    # sort("title", ASCENDING):
    # Sorts books alphabetically by title.
    #
    # skip(2):
    # Skips the first two documents.
    #
    # limit(2):
    # Retrieves only the next two documents.
    #
    # Therefore, this query retrieves page 2.

    for b in books.find().sort(
        "title", ASCENDING
    ).skip(2).limit(2):

        print(f" {b['_id']} {b['title']}")


    # ------------------------------------------------------
    # PART F: Handle duplicate book IDs
    # ------------------------------------------------------

    # MongoDB requires every _id to be unique.
    #
    # The book with ID B103 already exists.
    #
    # We intentionally attempt to insert another
    # book with the same ID to demonstrate
    # duplicate key exception handling.

    try:

        books.insert_one({

            "_id": "B103",
            "title": "Cloud Computing",
            "price": 500,
            "copies": 2

        })


    # MongoDB rejects the duplicate document.
    #
    # DuplicateKeyError is caught by this block.
    #
    # The program continues executing after
    # displaying the error message.

    except DuplicateKeyError:

        print("Error: Book id B103 already exists")


    # ------------------------------------------------------
    # PART G: Count total books
    # ------------------------------------------------------

    # count_documents({}) counts all documents.
    #
    # Six books were successfully inserted.
    #
    # The duplicate insertion failed.
    #
    # Therefore, the total remains six.

    print("Total books:", books.count_documents({}))


    # ------------------------------------------------------
    # PART H: Close MongoDB connection
    # ------------------------------------------------------

    # Release resources associated with MongoClient.

    client.close()


# ----------------------------------------------------------
# PART I: Handle database connection failures
# ----------------------------------------------------------

# This block executes when a ConnectionFailure
# or one of its subclasses is raised.
#
# ServerSelectionTimeoutError is a subclass
# of ConnectionFailure.
#
# Instead of displaying a long Python traceback,
# the program displays a readable error message.

except ConnectionFailure:

    print("Error: Cannot connect to MongoDB server")


# ==========================================================
# END OF PROGRAM
# ==========================================================
