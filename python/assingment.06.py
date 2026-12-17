
# ==========================================================
# Assignment 6: Canteen Coupon Counters
# with Synchronized Threads
# ==========================================================

# AIM:
# To implement a canteen coupon distribution system
# using multithreading, shared variables and thread
# synchronization with the help of a Lock.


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

# Step 5: Required libraries.
#
# threading:
# Used to create and manage multiple threads.
# It also provides Lock for thread synchronization.
#
# time:
# Used to introduce a small delay between requests.
#
# Both modules are included in Python's standard library.
# No external package installation is required.
#
# Do not execute:
# pip install threading
# pip install time

# NOTE:
# If Python and VS Code are already installed,
# skip the installation steps.


# ==========================================================
# HOW TO RUN THIS PROGRAM
# ==========================================================

# Step 1: Open the Python_Assignments folder.
#
# Step 2: Create a folder named Assignment_06.
#
# Step 3: Open Assignment_06 in VS Code.
#
# Step 4: Create a file named assignment_6.py.
#
# Step 5: Copy this entire code into the file.
#
# Step 6: Save the file using Ctrl + S.
#
# Step 7: Open the terminal using Ctrl + `.
#
# Step 8: Execute the following command:
#
# python assignment_6.py
#
# Alternative command for Windows:
#
# py assignment_6.py
#
# Step 9: Observe how three counters sell coupons
# and reject requests after the coupons are sold out.
#
# Step 10: Run the program multiple times.
#
# The order of counter execution might change,
# but the final summary will remain the same.
#
# No keyboard input is required.


# ==========================================================
# PROGRAM STARTS HERE
# ==========================================================


# ----------------------------------------------------------
# PART A: Import required libraries
# ----------------------------------------------------------

# threading is used to create multiple threads
# and synchronize access to shared variables.

import threading

# time is used to introduce a small execution delay.

import time


# ----------------------------------------------------------
# PART B: Initialize shared variables
# ----------------------------------------------------------

# Total number of lunch coupons available.

coupons_left = 10

# Number of coupons successfully sold.

sold = 0

# Number of requests rejected because
# no coupons are available.

rejected = 0


# ----------------------------------------------------------
# PART C: Create a thread lock
# ----------------------------------------------------------

# A Lock allows only one thread at a time
# to execute the protected section of code.
#
# Without synchronization, multiple threads might
# access and modify the same shared variables
# at the same time.
#
# This problem is known as a race condition.

lock = threading.Lock()


# ----------------------------------------------------------
# PART D: Define the counter function
# ----------------------------------------------------------

# Each counter executes the same function.
#
# name:
# Stores the counter name.
#
# requests:
# Stores the number of coupon requests
# received by the counter.

def counter(name, requests):

    # The global keyword allows this function
    # to modify variables declared outside it.

    global coupons_left, sold, rejected


    # Process every coupon request.
    #
    # Each counter receives 4 requests.
    #
    # The underscore (_) is used because
    # the loop variable itself is not required.

    for _ in range(requests):

        # Acquire the lock before accessing
        # the shared variables.
        #
        # Only one thread at a time executes
        # the code inside this block.
        #
        # The lock is automatically released
        # when the with block finishes.

        with lock:

            # Check whether coupons are available.

            if coupons_left > 0:

                # Reduce the available coupons by one.

                coupons_left -= 1

                # Increase the number of sold coupons.

                sold += 1

                # Display the successful transaction.

                print(
                    f"{name} sold a coupon, "
                    f"left = {coupons_left}"
                )

            else:

                # No coupons are available.
                # Increase the rejected request count.

                rejected += 1

                # Display the rejection message.

                print(
                    f"{name}: SOLD OUT, request rejected"
                )


        # Pause the current thread for 0.01 seconds.
        #
        # 0.01 seconds = 10 milliseconds.
        #
        # This gives other threads an opportunity
        # to execute.
        #
        # The delay is outside the lock so other
        # counters are not blocked during the pause.

        time.sleep(0.01)


# ----------------------------------------------------------
# PART E: Create and start multiple threads
# ----------------------------------------------------------

# Create an empty list to store thread objects.

threads = []


# Create three counter threads.
#
# range(1, 4) produces:
# 1, 2, 3
#
# Counter-1
# Counter-2
# Counter-3

for i in range(1, 4):

    # Create a new thread.
    #
    # target:
    # Specifies the function executed by the thread.
    #
    # args:
    # Specifies the arguments passed to the function.
    #
    # Each counter receives 4 coupon requests.

    t = threading.Thread(
        target=counter,
        args=(f"Counter-{i}", 4)
    )

    # Store the thread object in the list.

    threads.append(t)

    # Start the thread.
    #
    # Python begins executing the counter function
    # in a separate thread.

    t.start()


# ----------------------------------------------------------
# PART F: Wait for all threads to finish
# ----------------------------------------------------------

# join() makes the main program wait until
# the specified thread finishes execution.
#
# Without join(), the main program might print
# the summary before all counters finish.

for t in threads:

    t.join()


# ----------------------------------------------------------
# PART G: Display the final summary
# ----------------------------------------------------------

# Display the total number of coupons sold.

print("Coupons sold:", sold)

# Display the total number of rejected requests.

print("Requests rejected:", rejected)

# Display the remaining number of coupons.

print("Coupons left:", coupons_left)


# ==========================================================
# END OF PROGRAM
# ==========================================================
