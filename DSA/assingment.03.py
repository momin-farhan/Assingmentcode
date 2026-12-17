
# ==========================================================
# Assignment 3: Singly Linked List
# File: assignment_03.py
# ==========================================================

# AIM:
# To implement a singly linked list and perform
# insertion, deletion, searching, counting,
# middle element detection and reversal.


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
# 6. Create a file named assignment_03.py.
#
# 7. Copy this program into the file.
#
# 8. Save the file using Ctrl + S.
#
# 9. Open the VS Code terminal and execute:
#
#    python assignment_03.py
#
# 10. No keyboard input is required.
#     The program uses predefined values.


# ==========================================================
# PART 1: CREATE A NODE CLASS
# ==========================================================

# A node contains two components:
#
# 1. data - Stores the actual value.
# 2. next - Stores a reference to the next node.
#
# None indicates that there is no next node.

class Node:

    def __init__(self, data):

        # Store the value inside the node.

        self.data = data

        # Initially, the node is not connected
        # to another node.

        self.next = None


# ==========================================================
# PART 2: CREATE A SINGLY LINKED LIST CLASS
# ==========================================================

class SinglyLinkedList:

    def __init__(self):

        # The head stores a reference to
        # the first node of the linked list.
        #
        # Initially, the linked list is empty.

        self.head = None


    # ======================================================
    # PART 3: INSERT AT THE BEGINNING
    # ======================================================

    def insert_begin(self, data):

        # Create a new node.

        node = Node(data)

        # Connect the new node to the current head.

        node.next = self.head

        # Make the new node the head.

        self.head = node


    # ======================================================
    # PART 4: INSERT AT THE END
    # ======================================================

    def insert_end(self, data):

        # Create a new node.

        node = Node(data)

        # If the linked list is empty,
        # make the new node the head.

        if self.head is None:

            self.head = node

            return

        # Start traversal from the first node.
        #
        # cur represents the current node.

        cur = self.head

        # Move forward until the last node is reached.
        #
        # The last node has next = None.

        while cur.next:

            cur = cur.next

        # Connect the last node to the new node.

        cur.next = node


    # ======================================================
    # PART 5: INSERT AT A SPECIFIC POSITION
    # ======================================================

    def insert_at(self, pos, data):

        """Insert at a zero-based position."""

        # Negative positions are invalid.

        if pos < 0:

            raise IndexError("Invalid position")

        # Position 0 represents the beginning.

        if pos == 0:

            return self.insert_begin(data)

        # Start traversal from the head.

        cur = self.head

        # Move to the node immediately before
        # the requested insertion position.

        for _ in range(pos - 1):

            # Stop if the end of the list is reached.

            if cur is None:

                break

            cur = cur.next

        # If the requested position is outside
        # the linked list, raise an exception.

        if cur is None:

            raise IndexError("Invalid position")

        # Create the new node.

        node = Node(data)

        # Connect the new node to the next node.
        #
        # Then connect the current node
        # to the newly created node.

        node.next, cur.next = cur.next, node


    # ======================================================
    # PART 6: DELETE A NODE
    # ======================================================

    def delete(self, key):

        # prev stores the previous node.
        # cur stores the current node.

        prev, cur = None, self.head

        # Traverse the linked list until the
        # required value is found.

        while cur and cur.data != key:

            prev, cur = cur, cur.next

        # If cur becomes None,
        # the requested value does not exist.

        if cur is None:

            return False

        # CASE 1:
        # Delete the first node.
        #
        # If prev is None, the current node
        # is the head.

        if prev is None:

            self.head = cur.next

        # CASE 2:
        # Delete a middle or last node.
        #
        # Connect the previous node directly
        # to the next node.

        else:

            prev.next = cur.next

        # Return True after successful deletion.

        return True


    # ======================================================
    # PART 7: SEARCH FOR AN ELEMENT
    # ======================================================

    def search(self, key):

        # Start from the head.
        #
        # Position counting starts from zero.

        cur, pos = self.head, 0

        # Traverse every node.

        while cur:

            # Compare the current node's data
            # with the required value.

            if cur.data == key:

                return pos

            # Move to the next node and
            # increase the position counter.

            cur, pos = cur.next, pos + 1

        # Return -1 when the value is not found.

        return -1


    # ======================================================
    # PART 8: REVERSE THE LINKED LIST
    # ======================================================

    def reverse(self):

        # Three references are used:
        #
        # prev - Previous node.
        # cur  - Current node.
        # nxt  - Next node.

        prev, cur = None, self.head

        # Traverse every node.

        while cur:

            # Save the next node before
            # changing the current connection.

            nxt = cur.next

            # Reverse the current node's connection.

            cur.next = prev

            # Move both references forward.

            prev, cur = cur, nxt

        # The original last node becomes
        # the new head.

        self.head = prev


    # ======================================================
    # PART 9: FIND THE MIDDLE ELEMENT
    # ======================================================

    def middle(self):

        # Use the slow and fast pointer technique.
        #
        # slow moves one node at a time.
        # fast moves two nodes at a time.

        slow = fast = self.head

        # Continue until the fast pointer
        # reaches the end.

        while fast and fast.next:

            slow, fast = slow.next, fast.next.next

        # When fast reaches the end,
        # slow points to the middle node.
        #
        # Return None if the list is empty.

        return slow.data if slow else None


    # ======================================================
    # PART 10: TRAVERSE THE LINKED LIST
    # ======================================================

    def values(self):

        # Create an empty Python list
        # to store the node values.

        result, cur = [], self.head

        # Traverse every node.

        while cur:

            # Add the current node's data.

            result.append(cur.data)

            # Move to the next node.

            cur = cur.next

        # Return all collected values.

        return result


    # ======================================================
    # PART 11: DISPLAY THE LINKED LIST
    # ======================================================

    def __str__(self):

        # __str__ is a Python special method.
        #
        # It controls the output when an object
        # is passed to print().
        #
        # map(str, self.values()) converts
        # every node value into a string.
        #
        # join() connects the values using arrows.

        return " -> ".join(
            map(str, self.values())
        ) + " -> None"


    # ======================================================
    # PART 12: COUNT THE NUMBER OF NODES
    # ======================================================

    def __len__(self):

        # __len__ is a Python special method.
        #
        # It allows us to use len(lst).
        #
        # values() collects all node values.
        # len() returns the number of values.

        return len(self.values())


# ==========================================================
# PART 13: CREATE THE LINKED LIST
# ==========================================================

# Create an object of the SinglyLinkedList class.

lst = SinglyLinkedList()

# Insert three initial values at the end.

for x in (20, 30, 40):

    lst.insert_end(x)

print("Created            :", lst)


# ==========================================================
# PART 14: PERFORM INSERTION OPERATIONS
# ==========================================================

# Insert 10 at the beginning.

lst.insert_begin(10)

print("Insert 10 at begin :", lst)


# Insert 50 at the end.

lst.insert_end(50)

print("Insert 50 at end   :", lst)


# Insert 25 at position 2.
#
# Position counting starts from zero.

lst.insert_at(2, 25)

print("Insert 25 at pos 2 :", lst)


# ==========================================================
# PART 15: PERFORM DELETION OPERATIONS
# ==========================================================

# Delete the first node containing 10.

lst.delete(10)

print("Delete head (10)   :", lst)


# Delete the middle node containing 30.

lst.delete(30)

print("Delete middle (30) :", lst)


# Delete the last node containing 50.

lst.delete(50)

print("Delete tail (50)   :", lst)


# Attempt to delete a value that does not exist.
#
# delete() returns False if the value is missing.

print(
    "Delete 99          :",
    "Deleted" if lst.delete(99) else "Not found"
)


# ==========================================================
# PART 16: SEARCH FOR AN ELEMENT
# ==========================================================

# Search for the value 40.
#
# Expected position: 2.

print("Search 40          : position", lst.search(40))


# ==========================================================
# PART 17: COUNT THE NODES
# ==========================================================

# len(lst) internally calls the __len__ method.

print("Length             :", len(lst))


# ==========================================================
# PART 18: FIND THE MIDDLE ELEMENT
# ==========================================================

# Find the middle element using
# the slow and fast pointer technique.

print("Middle element     :", lst.middle())


# ==========================================================
# PART 19: REVERSE THE LINKED LIST
# ==========================================================

lst.reverse()

print("Reversed           :", lst)


# ==========================================================
# PART 20: HANDLE AN INVALID POSITION
# ==========================================================

# The linked list contains only three nodes.
#
# Position 10 is invalid.
#
# Use try-except to handle the IndexError
# without terminating the program.

try:

    lst.insert_at(10, 5)

except IndexError as e:

    print("Insert at pos 10   :", e)


# ==========================================================
# END OF ASSIGNMENT 3
# ==========================================================
