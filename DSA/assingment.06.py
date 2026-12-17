
# ==========================================================
# Assignment 6: Queues and Their Applications
# File: assignment_06.py
# ==========================================================

# AIM:
# To implement circular and linked list-based queues
# and simulate Round Robin CPU scheduling.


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
# 6. Create a file named assignment_06.py.
#
# 7. Copy this program into the file.
#
# 8. Save the file using Ctrl + S.
#
# 9. Open the VS Code terminal and execute:
#
#    python assignment_06.py
#
# 10. No keyboard input is required.
#     The program uses predefined values.


# ==========================================================
# PART 1: CIRCULAR QUEUE USING AN ARRAY
# ==========================================================

# A queue follows the FIFO principle.
#
# FIFO = First In, First Out.
#
# The first element inserted is the first
# element removed from the queue.
#
# A circular queue reuses empty array positions
# by wrapping around to the beginning.

class CircularQueue:

    """Queue using a fixed-size array."""

    def __init__(self, capacity):

        # Create a fixed-size array.
        #
        # Initially, all positions contain None.

        self.items = [None] * capacity

        # front stores the index of the first element.

        self.front = 0

        # size stores the number of elements
        # currently present in the queue.

        self.size = 0


    # ======================================================
    # PART 2: ENQUEUE OPERATION
    # ======================================================

    def enqueue(self, x):

        # Enqueue means inserting a new element
        # at the rear of the queue.

        # Check whether the queue is full.

        if self.size == len(self.items):

            raise OverflowError("Queue Overflow")

        # Calculate the next available rear position.
        #
        # The modulo operator (%) allows the index
        # to wrap around to the beginning.
        #
        # Example:
        #
        # (2 + 2) % 4 = 0

        rear = (self.front + self.size) % len(self.items)

        # Insert the new element.

        self.items[rear] = x

        # Increase the number of stored elements.

        self.size += 1


    # ======================================================
    # PART 3: DEQUEUE OPERATION
    # ======================================================

    def dequeue(self):

        # Dequeue means removing the first element
        # from the queue.

        # Check whether the queue is empty.

        if self.size == 0:

            raise IndexError("Queue Underflow")

        # Store the front element before removing it.

        x = self.items[self.front]

        # Clear the occupied array position.

        self.items[self.front] = None

        # Move the front index to the next position.
        #
        # Modulo ensures that the index wraps around.

        self.front = (
            self.front + 1
        ) % len(self.items)

        # Decrease the number of elements.

        self.size -= 1

        # Return the removed element.

        return x


# ==========================================================
# PART 4: CREATE NODE CLASS
# ==========================================================

# Each linked list node contains:
#
# data - Stores the actual value.
# next - References the next node.

class Node:

    def __init__(self, data):

        self.data = data

        self.next = None


# ==========================================================
# PART 5: QUEUE USING A LINKED LIST
# ==========================================================

class LinkedQueue:

    def __init__(self):

        # front references the first node.
        #
        # rear references the last node.
        #
        # Both are None when the queue is empty.

        self.front = None

        self.rear = None


    # ======================================================
    # PART 6: ENQUEUE IN LINKED QUEUE
    # ======================================================

    def enqueue(self, x):

        # Create a new node.

        node = Node(x)

        # CASE 1:
        # The queue is empty.

        if self.rear is None:

            # The new node becomes both
            # the front and rear.

            self.front = node

            self.rear = node

        # CASE 2:
        # The queue already contains elements.

        else:

            # Connect the current rear node
            # to the newly created node.

            self.rear.next = node

            # Update the rear reference.

            self.rear = node


    # ======================================================
    # PART 7: DEQUEUE FROM LINKED QUEUE
    # ======================================================

    def dequeue(self):

        # Check whether the queue is empty.

        if self.front is None:

            raise IndexError("Queue Underflow")

        # Store the first node's value.

        x = self.front.data

        # Move front to the next node.

        self.front = self.front.next

        # If the last remaining node was removed,
        # the queue becomes empty.
        #
        # Therefore, rear must also become None.

        if self.front is None:

            self.rear = None

        # Return the removed value.

        return x


    # ======================================================
    # PART 8: CHECK WHETHER QUEUE IS EMPTY
    # ======================================================

    def is_empty(self):

        # Return True when no nodes exist.

        return self.front is None


    # ======================================================
    # PART 9: DISPLAY QUEUE VALUES
    # ======================================================

    def values(self):

        # Create an empty list to store node values.

        result = []

        # Start traversal from the front.

        cur = self.front

        # Continue until the last node is reached.

        while cur:

            # Store the current node's value.

            result.append(cur.data)

            # Move to the next node.

            cur = cur.next

        return result


# ==========================================================
# PART 10: ROUND ROBIN CPU SCHEDULING
# ==========================================================

# Round Robin is a CPU scheduling algorithm.
#
# Each process receives a fixed amount
# of CPU execution time.
#
# This fixed time is called the time quantum.
#
# If a process does not finish within its quantum,
# it returns to the rear of the ready queue.
#
# The process waits until its next turn.
#
# This assignment assumes all processes arrive
# at time zero.

def round_robin(processes, quantum):

    """CPU scheduling; all processes arrive at time 0."""

    # Create a linked queue for ready processes.

    queue = LinkedQueue()

    # Store the current CPU time.

    time = 0

    # Store completion times of finished processes.

    done = {}

    # Convert the process list into a dictionary.
    #
    # Example:
    #
    # {"P1": 7, "P2": 4, "P3": 2}
    #
    # This preserves the original burst times.

    burst = dict(processes)


    # ======================================================
    # PART 11: ADD PROCESSES TO READY QUEUE
    # ======================================================

    for name, b in processes:

        # Each queue entry contains:
        #
        # Process name
        # Remaining burst time

        queue.enqueue((name, b))


    # ======================================================
    # PART 12: EXECUTE PROCESSES
    # ======================================================

    # Continue scheduling until all processes finish.

    while not queue.is_empty():

        # Remove the first process from the queue.

        name, remaining = queue.dequeue()

        # Determine how long the process should run.
        #
        # If remaining time is smaller than quantum,
        # execute only for the remaining time.
        #
        # Example:
        #
        # quantum = 3
        # remaining = 2
        #
        # run = min(3, 2) = 2

        run = min(quantum, remaining)

        # Display the execution interval.

        print(f" Time {time:>2}-{time + run:<2} : {name}")

        # Update the current CPU time.

        time += run


        # ==================================================
        # PART 13: CHECK PROCESS COMPLETION
        # ==================================================

        # CASE 1:
        # The process requires more execution time.

        if remaining > run:

            # Calculate the remaining burst time.
            #
            # Insert the unfinished process
            # at the rear of the queue.

            queue.enqueue((name, remaining - run))

        # CASE 2:
        # The process has completed execution.

        else:

            # Record its completion time.

            done[name] = time


    # ======================================================
    # PART 14: CALCULATE SCHEDULING STATISTICS
    # ======================================================

    # Turnaround Time = Completion Time - Arrival Time
    #
    # All arrival times are zero in this assignment.
    #
    # Therefore:
    #
    # Turnaround Time = Completion Time
    #
    # Waiting Time = Turnaround Time - Burst Time

    print(" Process Burst Turnaround Waiting")

    for name, _ in processes:

        print(
            f" {name:<7} "
            f"{burst[name]:>5} "
            f"{done[name]:>10} "
            f"{done[name] - burst[name]:>7}"
        )


    # ======================================================
    # PART 15: CALCULATE AVERAGE WAITING TIME
    # ======================================================

    # Average Waiting Time =
    # Total Waiting Time / Number of Processes

    avg = sum(
        done[n] - burst[n]
        for n in done
    ) / len(done)

    # Display the result with two decimal places.

    print(f" Average waiting time: {avg:.2f}")


# ==========================================================
# PART 16: TEST CIRCULAR QUEUE
# ==========================================================

print("--- Circular queue using array (capacity 4) ---")

# Create a circular queue with capacity 4.

q = CircularQueue(4)

# Insert four elements.

for x in (10, 20, 30, 40):

    q.enqueue(x)

print("Full queue array :", q.items)


# ==========================================================
# PART 17: TEST QUEUE OVERFLOW
# ==========================================================

# The queue is already full.
#
# Inserting another element causes overflow.

try:

    q.enqueue(50)

except OverflowError as e:

    print("Enqueue 50       :", e)


# ==========================================================
# PART 18: REMOVE ELEMENTS
# ==========================================================

# Remove the first two elements.
#
# This creates empty positions at indices 0 and 1.

print("Dequeue          :", q.dequeue())

print("Dequeue          :", q.dequeue())


# ==========================================================
# PART 19: TEST CIRCULAR WRAPAROUND
# ==========================================================

# Insert new elements into the previously
# occupied array positions.

q.enqueue(50)

q.enqueue(60)

print(
    "After 50, 60     :",
    q.items,
    "front index =",
    q.front
)


# ==========================================================
# PART 20: DISPLAY FIFO REMOVAL ORDER
# ==========================================================

# Remove every remaining element.
#
# range(q.size) uses the initial queue size.
#
# Elements are removed according to FIFO,
# not according to their physical array positions.

print(
    "Removal order    :",
    [q.dequeue() for _ in range(q.size)]
)


# ==========================================================
# PART 21: TEST QUEUE UNDERFLOW
# ==========================================================

# The queue is empty.
#
# Another dequeue operation causes underflow.

try:

    q.dequeue()

except IndexError as e:

    print("Dequeue empty    :", e)


# ==========================================================
# PART 22: TEST LINKED QUEUE
# ==========================================================

print("\n--- Queue using linked list ---")

# Create a linked queue.

lq = LinkedQueue()

# Insert three people into the queue.

for name in ("Asha", "Ravi", "Meena"):

    lq.enqueue(name)

# Display the original queue.

print("Queue    :", lq.values())

# Serve the first person.

print("Served   :", lq.dequeue())

# Display the remaining people.

print("Waiting  :", lq.values())


# ==========================================================
# PART 23: TEST ROUND ROBIN SCHEDULING
# ==========================================================

print(
    "\n--- Application: Round Robin scheduling "
    "(quantum = 3) ---"
)

# Process burst times:
#
# P1 = 7 time units
# P2 = 4 time units
# P3 = 2 time units
#
# Time quantum = 3
#
# All processes arrive at time zero.

round_robin(
    [
        ("P1", 7),
        ("P2", 4),
        ("P3", 2)
    ],
    3
)


# ==========================================================
# END OF ASSIGNMENT 6
# ==========================================================
