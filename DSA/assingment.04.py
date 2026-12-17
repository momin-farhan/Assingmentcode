
# ==========================================================
# Assignment 4: Circular and Doubly Linked Lists
# File: assignment_04.py
# ==========================================================

# AIM:
# To implement circular and doubly linked lists
# and solve the Josephus problem.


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
# 6. Create a file named assignment_04.py.
#
# 7. Copy this program into the file.
#
# 8. Save the file using Ctrl + S.
#
# 9. Open the VS Code terminal and execute:
#
#    python assignment_04.py
#
# 10. No keyboard input is required.
#     The program uses predefined values.


# ==========================================================
# PART 1: CREATE A NODE CLASS
# ==========================================================

# Each node contains three components:
#
# data - Stores the actual value.
# prev - References the previous node.
# next - References the next node.
#
# The circular linked list uses data and next.
# The doubly linked list uses all three components.

class Node:

    def __init__(self, data):

        self.data = data

        self.prev = None

        self.next = None


# ==========================================================
# PART 2: CIRCULAR LINKED LIST
# ==========================================================

# In a circular linked list, the last node
# points back to the first node.
#
# Unlike a singly linked list, the last node
# does not point to None.

class CircularLinkedList:

    def __init__(self):

        # Initially, the circular list is empty.
        #
        # tail references the last node.
        # tail.next references the first node.

        self.tail = None


    # ======================================================
    # PART 3: INSERT AT THE END
    # ======================================================

    def insert_end(self, data):

        # Create a new node.

        node = Node(data)

        # CASE 1:
        # The circular linked list is empty.

        if self.tail is None:

            # A single node points to itself.

            node.next = node

        # CASE 2:
        # The circular linked list already contains nodes.

        else:

            # Connect the new node to the head.

            node.next = self.tail.next

            # Connect the old tail to the new node.

            self.tail.next = node

        # Update the tail reference.

        self.tail = node


    # ======================================================
    # PART 4: INSERT AT THE BEGINNING
    # ======================================================

    def insert_begin(self, data):

        # Save the existing tail reference.

        old_tail = self.tail

        # Insert the new node using insert_end().

        self.insert_end(data)

        # If the list was not empty,
        # restore the original tail.
        #
        # The new node automatically becomes
        # the head of the circular list.

        if old_tail:

            self.tail = old_tail


    # ======================================================
    # PART 5: DELETE A NODE
    # ======================================================

    def delete(self, key):

        # Return False if the list is empty.

        if self.tail is None:

            return False

        # prev starts at the tail.
        # cur starts at the head.

        prev, cur = self.tail, self.tail.next

        # Circular lists do not end with None.
        #
        # Therefore, traversal continues until
        # the value is found or a full circle
        # has been completed.

        while True:

            # Check whether the current node
            # contains the required value.

            if cur.data == key:

                # CASE 1:
                # The list contains only one node.

                if cur is prev:

                    self.tail = None

                # CASE 2:
                # The list contains multiple nodes.

                else:

                    # Skip the node being deleted.

                    prev.next = cur.next

                    # If the deleted node is the tail,
                    # update the tail reference.

                    if cur is self.tail:

                        self.tail = prev

                return True

            # Move both references forward.

            prev, cur = cur, cur.next

            # If prev reaches the tail again,
            # the complete list has been searched.

            if prev is self.tail:

                return False


    # ======================================================
    # PART 6: TRAVERSE THE CIRCULAR LINKED LIST
    # ======================================================

    def values(self):

        # Return an empty list if no nodes exist.

        if self.tail is None:

            return []

        # Start traversal from the head.

        result, cur = [], self.tail.next

        while True:

            # Store the current node's data.

            result.append(cur.data)

            # Stop after visiting the tail.

            if cur is self.tail:

                return result

            # Move to the next node.

            cur = cur.next


    # ======================================================
    # PART 7: DISPLAY THE CIRCULAR LINKED LIST
    # ======================================================

    def __str__(self):

        # Collect all node values.

        v = self.values()

        # Display the circular connection.
        #
        # (head) indicates that the last node
        # points back to the first node.

        return (
            " -> ".join(map(str, v)) + " -> (head)"
            if v else "Empty"
        )


# ==========================================================
# PART 8: DOUBLY LINKED LIST
# ==========================================================

# A doubly linked list contains two references
# in every node.
#
# prev - Points to the previous node.
# next - Points to the next node.
#
# This allows traversal in both directions.

class DoublyLinkedList:

    def __init__(self):

        # Initially, both head and tail are None.

        self.head = self.tail = None


    # ======================================================
    # PART 9: INSERT AT THE END
    # ======================================================

    def insert_end(self, data):

        node = Node(data)

        # CASE 1:
        # The linked list is empty.

        if self.tail is None:

            self.head = self.tail = node

        # CASE 2:
        # The linked list already contains nodes.

        else:

            # Connect the new node to the old tail.
            #
            # Connect the old tail to the new node.

            node.prev, self.tail.next = self.tail, node

            # Update the tail.

            self.tail = node


    # ======================================================
    # PART 10: INSERT AT THE BEGINNING
    # ======================================================

    def insert_begin(self, data):

        node = Node(data)

        # If the linked list is empty,
        # the new node becomes both head and tail.

        if self.head is None:

            self.head = self.tail = node

        else:

            # Connect the new node to the old head.
            #
            # Connect the old head back to the new node.

            node.next, self.head.prev = self.head, node

            # Update the head reference.

            self.head = node


    # ======================================================
    # PART 11: FIND A NODE
    # ======================================================

    def find(self, key):

        # Start searching from the head.

        cur = self.head

        # Continue until the required value
        # is found or the list ends.

        while cur and cur.data != key:

            cur = cur.next

        # Return the node if found.
        #
        # Otherwise, return None.

        return cur


    # ======================================================
    # PART 12: INSERT AFTER A SPECIFIC VALUE
    # ======================================================

    def insert_after(self, key, data):

        # Find the node containing the required value.

        cur = self.find(key)

        # Return False if the value does not exist.

        if cur is None:

            return False

        # If the required node is the tail,
        # use insert_end().

        if cur is self.tail:

            self.insert_end(data)

        else:

            # Create a new node.

            node = Node(data)

            # Connect the new node to both
            # its previous and next nodes.

            node.prev, node.next = cur, cur.next

            # Update the next node's previous reference.

            cur.next.prev = node

            # Update the current node's next reference.

            cur.next = node

        return True


    # ======================================================
    # PART 13: DELETE A NODE
    # ======================================================

    def delete(self, key):

        # Find the node that must be deleted.

        cur = self.find(key)

        # Return False if the value is missing.

        if cur is None:

            return False

        # Update the previous node's next reference.

        if cur.prev:

            cur.prev.next = cur.next

        # If there is no previous node,
        # the current node is the head.

        else:

            self.head = cur.next

        # Update the next node's previous reference.

        if cur.next:

            cur.next.prev = cur.prev

        # If there is no next node,
        # the current node is the tail.

        else:

            self.tail = cur.prev

        return True


    # ======================================================
    # PART 14: FORWARD TRAVERSAL
    # ======================================================

    def forward(self):

        # Start traversal from the head.

        result, cur = [], self.head

        while cur:

            result.append(cur.data)

            # Move towards the tail.

            cur = cur.next

        return result


    # ======================================================
    # PART 15: BACKWARD TRAVERSAL
    # ======================================================

    def backward(self):

        # Start traversal from the tail.

        result, cur = [], self.tail

        while cur:

            result.append(cur.data)

            # Move towards the head.

            cur = cur.prev

        return result


# ==========================================================
# PART 16: JOSEPHUS PROBLEM
# ==========================================================

# The Josephus problem involves n people
# standing in a circle.
#
# Every k-th person is removed from the circle.
#
# This process continues until only one person remains.
#
# n = Total number of people.
# k = Elimination interval.

def josephus(n, k):

    """Return the elimination order and survivor."""

    # Create a circular linked list.

    circle = CircularLinkedList()

    # Insert people numbered from 1 to n.

    for i in range(1, n + 1):

        circle.insert_end(i)

    # Start from the tail so that counting
    # begins with the first person.

    prev, order = circle.tail, []

    # Continue until only one node remains.
    #
    # A single remaining node points to itself.

    while prev.next is not prev:

        # Move k - 1 positions.

        for _ in range(k - 1):

            prev = prev.next

        # Record the person being eliminated.

        order.append(prev.next.data)

        # Remove that person from the circle.

        prev.next = prev.next.next

    # Return the elimination order
    # and the final surviving person.

    return order, prev.data


# ==========================================================
# PART 17: TEST CIRCULAR LINKED LIST
# ==========================================================

print("--- Circular linked list ---")

# Create a circular linked list object.

c = CircularLinkedList()

# Insert initial values.

for x in (10, 20, 30):

    c.insert_end(x)

print("Created          :", c)


# Insert 5 at the beginning.

c.insert_begin(5)

print("Insert 5 at begin:", c)


# Insert 40 at the end.

c.insert_end(40)

print("Insert 40 at end :", c)


# Delete the head node.

c.delete(5)

print("Delete head (5)  :", c)


# Delete the tail node.

c.delete(40)

print("Delete tail (40) :", c)


# Delete a middle node.

c.delete(20)

print("Delete 20        :", c)


# Attempt to delete a missing value.

print("Delete 99        :", c.delete(99))


# ==========================================================
# PART 18: TEST DOUBLY LINKED LIST
# ==========================================================

print("\n--- Doubly linked list ---")

# Create a doubly linked list object.

d = DoublyLinkedList()

# Insert initial values.

for x in (10, 20, 30):

    d.insert_end(x)

print("Created           :", d.forward())


# Insert 5 at the beginning.

d.insert_begin(5)

print("Insert 5 at begin :", d.forward())


# Insert 25 after node 20.

d.insert_after(20, 25)

print("Insert 25 after 20:", d.forward())


# Delete the head node.

d.delete(5)

print("Delete head (5)   :", d.forward())


# Delete the tail node.

d.delete(30)

print("Delete tail (30)  :", d.forward())


# Delete a middle node.

d.delete(20)

print("Delete 20         :", d.forward())


# Display nodes from head to tail.

print("Forward           :", d.forward())


# Display nodes from tail to head.

print("Backward          :", d.backward())


# ==========================================================
# PART 19: TEST JOSEPHUS PROBLEM
# ==========================================================

print("\n--- Application: Josephus problem (n=7, k=3) ---")

# Seven people stand in a circle.
#
# Every third person is eliminated.

order, survivor = josephus(7, 3)

# Display the elimination order.

print("Elimination order:", order)

# Display the last surviving person.

print("Survivor         :", survivor)


# ==========================================================
# END OF ASSIGNMENT 4
# ==========================================================
