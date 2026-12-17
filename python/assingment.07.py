
# ==========================================================
# Assignment 7: Student Records CRUD in MongoDB
# ==========================================================

# AIM:
# To connect Python with MongoDB and perform Create,
# Read, Update and Delete operations using PyMongo.


# ==========================================================
# STEP 1: INSTALL PYTHON
# ==========================================================

# Download Python 3 from:
# https://www.python.org/downloads/
#
# During Windows installation, select "Add Python to PATH"
# if the installer provides this option.
#
# Verify the installation using the terminal:
#
# python --version
#
# If Python is already installed, skip this step.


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
#
# If VS Code is already installed, skip this step.


# ==========================================================
# STEP 3: INSTALL MONGODB COMMUNITY SERVER
# ==========================================================

# 1. Open the following website:
#
# https://www.mongodb.com/try/download/community
#
# 2. Select a supported MongoDB Community Server version.
#
# 3. Select Windows as the platform.
#
# 4. Select MSI as the package type.
#
# 5. Download the installer.
#
# 6. Open the downloaded MSI file.
#
# 7. Accept the license agreement.
#
# 8. Select Complete installation.
#
# 9. Enable "Install MongoD as a Service".
#
# 10. Keep the default service name as MongoDB.
#
# 11. Keep the default data and log directories.
#
# 12. Select Install MongoDB Compass if the installer
#     provides this option.
#
# 13. Complete the installation.


# ==========================================================
# STEP 4: INSTALL MONGODB COMPASS (OPTIONAL)
# ==========================================================

# MongoDB Compass is a graphical interface used to
# view databases, collections and documents.
#
# If Compass was not installed with MongoDB,
# download it separately from:
#
# https://www.mongodb.com/try/download/compass
#
# Install and open MongoDB Compass.
#
# Enter the following connection string:
#
# mongodb://localhost:27017/
#
# Click Connect.
#
# If the connection succeeds, the local MongoDB
# server is accessible.
#
# IMPORTANT:
# MongoDB Compass is only a graphical interface.
# Installing Compass alone does not install
# the MongoDB database server.


# ==========================================================
# STEP 5: VERIFY MONGODB SERVER IS RUNNING
# ==========================================================

# On Windows:
#
# 1. Press Windows + R.
#
# 2. Type:
#
# services.msc
#
# 3. Press Enter.
#
# 4. Search for the MongoDB service.
#
# 5. Check whether its status is Running.
#
# 6. If the service is stopped, right-click it
#    and select Start.
#
# Alternative method:
#
# Open Command Prompt as Administrator.
# Execute:
#
# net start MongoDB
#
# MongoDB normally runs on port 27017.


# ==========================================================
# STEP 6: CREATE THE ASSIGNMENT FOLDER
# ==========================================================

# 1. Open the Python_Assignments folder.
#
# 2. Create a folder named Assignment_07.
#
# 3. Open Assignment_07 in VS Code.
#
# 4. Create a Python file named assignment_7.py.
#
# 5. Copy this entire program into the file.
#
# 6. Save the file using Ctrl + S.


# ==========================================================
# STEP 7: INSTALL THE REQUIRED PYTHON PACKAGE
# ==========================================================

# PyMongo is an external Python package used
# to communicate with a MongoDB database.
#
# Open the VS Code terminal using Ctrl + `.
#
# Execute:
#
# python -m pip install pymongo
#
# Wait until the installation finishes.
#
# Verify the package installation:
#
# python -m pip show pymongo
#
# Verify that Python can import PyMongo:
#
# python -c "import pymongo; print(pymongo.version)"
#
# If the python command does not work on Windows:
#
# py -m pip install pymongo
#
# No other external Python packages are required.


# ==========================================================
# STEP 8: RUN THE PROGRAM
# ==========================================================

# 1. Ensure the MongoDB server is running.
#
# 2. Ensure PyMongo is installed.
#
# 3. Open the Assignment_07 folder in VS Code.
#
# 4. Save assignment_7.py.
#
# 5. Open the terminal using Ctrl + `.
#
# 6. Execute:
#
# python assignment_7.py
#
# Alternative Windows command:
#
# py assignment_7.py
#
# 7. Observe the CRUD operation results.
#
# No keyboard input is required.
#
# IMPORTANT:
# This program automatically creates the database
# and collection when documents are inserted.
#
# WARNING:
# This program deletes all existing documents from
# the mca_lab.students collection before inserting
# the sample records.
#
# Use this program only with a dedicated practice
# database. Do not use it with important student data.


# ==========================================================
# PROGRAM STARTS HERE
# ==========================================================


# ----------------------------------------------------------
# PART A: Import the MongoDB client
# ----------------------------------------------------------

# MongoClient is provided by the pymongo package.
#
# It allows Python to communicate with MongoDB.

from pymongo import MongoClient


# ----------------------------------------------------------
# PART B: Connect to MongoDB
# ----------------------------------------------------------

# localhost refers to the current computer.
#
# 27017 is the default MongoDB server port.
#
# MongoClient creates a client for the local server.
# The connection is used when database operations run.

client = MongoClient("mongodb://localhost:27017/")


# Select the database and collection.
#
# Database name: mca_lab
# Collection name: students
#
# A MongoDB collection is similar to a table
# in a relational database.
#
# A MongoDB document is similar to a record.

students = client["mca_lab"]["students"]


# ----------------------------------------------------------
# PART C: Clear existing documents
# ----------------------------------------------------------

# delete_many() deletes multiple documents.
#
# An empty dictionary {} matches every document.
#
# Therefore, delete_many({}) removes all documents
# from the students collection.
#
# This ensures the assignment starts with an empty
# collection every time the program runs.

students.delete_many({})


# ----------------------------------------------------------
# PART D: Create a reusable display function
# ----------------------------------------------------------

# This function displays student records.
#
# title:
# Heading displayed before the records.
#
# query:
# Filter used to retrieve specific documents.
#
# query=None means retrieve all documents.

def show(title, query=None):

    # Print the heading.

    print(title)

    # find() retrieves matching documents
    # from the MongoDB collection.
    #
    # It returns a cursor used to iterate
    # through the results.

    for s in students.find(query):

        # Access individual document fields.
        #
        # s['roll']  = Student roll number
        # s['name']  = Student name
        # s['city']  = Student city
        # s['marks'] = Student marks
        #
        # <6 and <7 provide left-aligned formatting.

        print(
            f" {s['roll']} "
            f"{s['name']:<6} "
            f"{s['city']:<7} "
            f"{s['marks']}"
        )


# ----------------------------------------------------------
# PART E: CREATE OPERATION
# ----------------------------------------------------------

# insert_many() inserts multiple documents
# into a MongoDB collection in a single call.
#
# Every student is represented using a dictionary.
#
# MongoDB automatically generates a unique _id
# field for each document if one is not provided.

result = students.insert_many([

    {
        "roll": 1,
        "name": "Asha",
        "city": "Pune",
        "marks": 78
    },

    {
        "roll": 2,
        "name": "Rohan",
        "city": "Nashik",
        "marks": 34
    },

    {
        "roll": 3,
        "name": "Meera",
        "city": "Pune",
        "marks": 91
    },

    {
        "roll": 4,
        "name": "Kunal",
        "city": "Satara",
        "marks": 56
    }

])


# inserted_ids contains the IDs of inserted documents.
#
# len() returns the number of inserted documents.

print("Inserted:", len(result.inserted_ids))


# ----------------------------------------------------------
# PART F: READ OPERATION
# ----------------------------------------------------------

# Display all student records.
#
# No filter is provided, so every document
# in the collection is retrieved.

show("All students:")


# Display only students belonging to Pune.
#
# {"city": "Pune"} is a MongoDB query filter.
#
# Only documents with city equal to Pune
# will be retrieved.

show("Students from Pune:", {"city": "Pune"})


# ----------------------------------------------------------
# PART G: UPDATE OPERATION
# ----------------------------------------------------------

# update_one() updates the first matching document.
#
# First argument:
# {"roll": 2}
#
# Finds the student whose roll number is 2.
#
# Second argument:
# {"$set": {"marks": 45}}
#
# The $set operator changes the marks field to 45.
#
# Rohan's original marks = 34
# Rohan's updated marks  = 45

result = students.update_one(
    {"roll": 2},
    {"$set": {"marks": 45}}
)


# modified_count returns the number of documents
# whose values were modified.

print("Updated:", result.modified_count)


# ----------------------------------------------------------
# PART H: DELETE OPERATION
# ----------------------------------------------------------

# delete_one() deletes the first document
# matching the given condition.
#
# {"roll": 4}
#
# This filter finds the student with roll number 4.
#
# Kunal's record will be deleted.

result = students.delete_one({"roll": 4})


# deleted_count returns the number
# of successfully deleted documents.

print("Deleted:", result.deleted_count)


# ----------------------------------------------------------
# PART I: Display final student records
# ----------------------------------------------------------

# Display the collection after updating Rohan's
# marks and deleting Kunal's record.

show("After update and delete:")


# count_documents({}) counts all documents
# in the students collection.
#
# Initially inserted = 4
# Deleted documents  = 1
# Remaining records  = 3

print("Total documents:", students.count_documents({}))


# ----------------------------------------------------------
# PART J: Close the database client
# ----------------------------------------------------------

# close() releases the resources associated
# with the MongoDB client.

client.close()


# ==========================================================
# END OF PROGRAM
# ==========================================================
