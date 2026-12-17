
# ==========================================================
# Assignment 5: Stacks and Their Applications
# File: assignment_05.py
# ==========================================================

# AIM:
# To implement stacks using arrays and linked lists,
# convert and evaluate expressions, and reverse strings.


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
# 6. Create a file named assignment_05.py.
#
# 7. Copy this program into the file.
#
# 8. Save the file using Ctrl + S.
#
# 9. Open the VS Code terminal and execute:
#
#    python assignment_05.py
#
# 10. No keyboard input is required.
#     The program uses predefined values.


# ==========================================================
# PART 1: STACK USING AN ARRAY
# ==========================================================

# A stack follows the LIFO principle.
#
# LIFO = Last In, First Out.
#
# The last element inserted is the first
# element removed from the stack.

class ArrayStack:

    def __init__(self, capacity=100):

        # Create a fixed-size array using a Python list.
        #
        # Initially, every position contains None.

        self.items = [None] * capacity

        # top stores the index of the last element.
        #
        # -1 indicates an empty stack.

        self.top = -1


    # ======================================================
    # PART 2: PUSH OPERATION
    # ======================================================

    def push(self, x):

        # Check whether the stack is full.
        #
        # If top reaches the final array index,
        # no additional elements can be inserted.

        if self.top == len(self.items) - 1:

            raise OverflowError("Stack Overflow")

        # Move top to the next available position.

        self.top += 1

        # Insert the value at the top position.

        self.items[self.top] = x


    # ======================================================
    # PART 3: POP OPERATION
    # ======================================================

    def pop(self):

        # Removing an element from an empty stack
        # causes stack underflow.

        if self.is_empty():

            raise IndexError("Stack Underflow")

        # Save the top element before removing it.

        x = self.items[self.top]

        # Clear the current position.

        self.items[self.top] = None

        # Move top one position backward.

        self.top -= 1

        # Return the removed element.

        return x


    # ======================================================
    # PART 4: PEEK OPERATION
    # ======================================================

    def peek(self):

        # Peek returns the top element
        # without removing it.

        if self.is_empty():

            raise IndexError("Stack is empty")

        return self.items[self.top]


    # ======================================================
    # PART 5: CHECK WHETHER STACK IS EMPTY
    # ======================================================

    def is_empty(self):

        # The stack is empty when top equals -1.

        return self.top == -1


    # ======================================================
    # PART 6: DISPLAY STACK VALUES
    # ======================================================

    def values(self):

        # Return only the occupied array positions.
        #
        # Python slicing excludes the ending index.

        return self.items[:self.top + 1]


# ==========================================================
# PART 7: NODE CLASS FOR LINKED STACK
# ==========================================================

class Node:

    def __init__(self, data, nxt=None):

        # data stores the actual value.
        # next references the next node.

        self.data = data

        self.next = nxt


# ==========================================================
# PART 8: STACK USING A LINKED LIST
# ==========================================================

class LinkedStack:

    def __init__(self):

        # Initially, the linked stack is empty.

        self.top = None


    def push(self, x):

        # Create a new node.
        #
        # Connect it to the existing top node.
        #
        # Make the new node the top.

        self.top = Node(x, self.top)


    def pop(self):

        # Check whether the stack is empty.

        if self.top is None:

            raise IndexError("Stack Underflow")

        # Store the value of the top node.

        x = self.top.data

        # Move top to the next node.

        self.top = self.top.next

        # Return the removed value.

        return x


# ==========================================================
# PART 9: OPERATOR PRECEDENCE
# ==========================================================

# Higher numbers represent higher precedence.
#
# Addition and subtraction: 1
# Multiplication and division: 2
# Exponentiation: 3
#
# In this assignment, ^ represents exponentiation.
#
# Python normally uses ** for exponentiation.

PRECEDENCE = {
    "+": 1,
    "-": 1,
    "*": 2,
    "/": 2,
    "^": 3
}


# ==========================================================
# PART 10: INFIX TO POSTFIX CONVERSION
# ==========================================================

# Infix:   5 + 3
# Postfix: 5 3 +
#
# In postfix notation, operators appear
# after their operands.

def infix_to_postfix(tokens, reverse_mode=False):

    """reverse_mode=True is used while building prefix."""

    # The stack temporarily stores operators.
    #
    # The output list stores the postfix expression.

    stack, output = ArrayStack(), []

    # Process each token from left to right.

    for t in tokens:

        # CASE 1:
        # Opening parenthesis.

        if t == "(":

            stack.push(t)


        # CASE 2:
        # Closing parenthesis.

        elif t == ")":

            # Remove operators until the opening
            # parenthesis is reached.

            while stack.peek() != "(":

                output.append(stack.pop())

            # Remove the opening parenthesis.

            stack.pop()


        # CASE 3:
        # The current token is an operator.

        elif t in PRECEDENCE:

            # Compare the current operator with
            # the operator at the top of the stack.

            while not stack.is_empty() and stack.peek() != "(":

                # Get the precedence of both operators.

                top = PRECEDENCE[stack.peek()]

                cur = PRECEDENCE[t]

                # Exponentiation is right-associative.

                right_assoc = (t == "^")

                # Prefix conversion reverses
                # the associativity comparison.

                if reverse_mode:

                    pop = (
                        top > cur
                        or (top == cur and right_assoc)
                    )

                else:

                    pop = (
                        top > cur
                        or (top == cur and not right_assoc)
                    )

                # Stop if the current operator
                # should remain ahead of the stacked operator.

                if not pop:

                    break

                # Move the stacked operator to output.

                output.append(stack.pop())

            # Push the current operator.

            stack.push(t)


        # CASE 4:
        # The current token is an operand.

        else:

            output.append(t)


    # Move all remaining operators to the output.

    while not stack.is_empty():

        output.append(stack.pop())

    return output


# ==========================================================
# PART 11: INFIX TO PREFIX CONVERSION
# ==========================================================

# Infix:  5 + 3
# Prefix: + 5 3
#
# Steps:
#
# 1. Reverse the infix tokens.
# 2. Swap opening and closing parentheses.
# 3. Convert the reversed expression to postfix.
# 4. Reverse the postfix result.

def infix_to_prefix(tokens):

    # Dictionary for swapping parentheses.

    swap = {
        "(": ")",
        ")": "("
    }

    # Reverse tokens and swap parentheses.
    #
    # swap.get(t, t) returns the original token
    # if it is not a parenthesis.

    reversed_tokens = [
        swap.get(t, t)
        for t in reversed(tokens)
    ]

    # Convert to postfix using reverse mode.
    #
    # [::-1] reverses the resulting list.

    return infix_to_postfix(
        reversed_tokens,
        reverse_mode=True
    )[::-1]


# ==========================================================
# PART 12: APPLY AN ARITHMETIC OPERATOR
# ==========================================================

# a represents the left operand.
# b represents the right operand.
# op represents the arithmetic operator.

def apply(a, op, b):

    if op == "+":

        return a + b

    if op == "-":

        return a - b

    if op == "*":

        return a * b

    if op == "/":

        return a / b

    # The remaining supported operator is ^.
    #
    # Python uses ** to calculate powers.

    return a ** b


# ==========================================================
# PART 13: EVALUATE POSTFIX EXPRESSION
# ==========================================================

# Postfix expressions are processed
# from left to right.

def evaluate_postfix(tokens):

    stack = ArrayStack()

    for t in tokens:

        # If the token is an operator,
        # remove two operands from the stack.

        if t in PRECEDENCE:

            # The first popped value is
            # the right operand.

            b = stack.pop()

            # The second popped value is
            # the left operand.

            a = stack.pop()

            # Perform the operation and push the result.

            stack.push(apply(a, t, b))

        else:

            # Convert numeric strings into float values.

            stack.push(float(t))

    # The final stack element contains the answer.

    return stack.pop()


# ==========================================================
# PART 14: EVALUATE PREFIX EXPRESSION
# ==========================================================

# Prefix expressions are processed
# from right to left.

def evaluate_prefix(tokens):

    stack = ArrayStack()

    for t in reversed(tokens):

        if t in PRECEDENCE:

            # Operand order is different
            # from postfix evaluation.

            a = stack.pop()

            b = stack.pop()

            # Calculate and store the result.

            stack.push(apply(a, t, b))

        else:

            stack.push(float(t))

    return stack.pop()


# ==========================================================
# PART 15: REVERSE A STRING USING STACK
# ==========================================================

def reverse_string(s):

    # Create a linked stack.

    stack = LinkedStack()

    # Push every character onto the stack.

    for ch in s:

        stack.push(ch)

    # Pop every character.
    #
    # Because the stack follows LIFO,
    # characters are returned in reverse order.
    #
    # join() combines the characters into a string.

    return "".join(stack.pop() for _ in s)


# ==========================================================
# PART 16: TEST ARRAY STACK
# ==========================================================

print("--- Stack using array (capacity 3) ---")

# Create a stack with a maximum capacity of 3.

s = ArrayStack(3)

# Insert three elements.

for x in (10, 20, 30):

    s.push(x)

    print("Push", x, "->", s.values())


# ==========================================================
# PART 17: TEST STACK OVERFLOW
# ==========================================================

# The stack already contains three elements.
#
# Attempting to insert 40 causes overflow.

try:

    s.push(40)

except OverflowError as e:

    print("Push 40 ->", e)


# ==========================================================
# PART 18: TEST PEEK AND POP
# ==========================================================

# Display the top element without removing it.

print("Peek       ->", s.peek())

# Remove elements until the stack becomes empty.

while not s.is_empty():

    print("Pop        ->", s.pop())


# ==========================================================
# PART 19: TEST STACK UNDERFLOW
# ==========================================================

# The stack is now empty.
#
# Attempting another pop causes underflow.

try:

    s.pop()

except IndexError as e:

    print("Pop        ->", e)


# ==========================================================
# PART 20: TEST LINKED STACK
# ==========================================================

print("\n--- Stack using linked list ---")

ls = LinkedStack()

# Insert characters A, B and C.

for x in "ABC":

    ls.push(x)

# Elements are removed in reverse insertion order.

print(
    "Pushed A, B, C. Popped:",
    ls.pop(),
    ls.pop(),
    ls.pop()
)


# ==========================================================
# PART 21: TEST EXPRESSION CONVERSION AND EVALUATION
# ==========================================================

print("\n--- Expression conversion and evaluation ---")

# Test three different expressions.
#
# Spaces separate every operand, operator
# and parenthesis.

for expr in (
    "( 5 + 3 ) * 2 - 8 / 4",
    "2 ^ 3 ^ 2",
    "10 - 4 - 3"
):

    # Split the expression into individual tokens.

    tokens = expr.split()

    # Convert infix to postfix and prefix.

    post = infix_to_postfix(tokens)

    pre = infix_to_prefix(tokens)

    # Display the original expression.

    print("Infix        :", expr)

    # Display the converted expressions.

    print("Postfix      :", " ".join(post))

    print("Prefix       :", " ".join(pre))

    # Evaluate both converted expressions.

    print("Postfix value:", evaluate_postfix(post))

    print("Prefix value :", evaluate_prefix(pre))

    print()


# ==========================================================
# PART 22: TEST STRING REVERSAL
# ==========================================================

print("--- String reversal using stack ---")

print("PYTHON ->", reverse_string("PYTHON"))


# ==========================================================
# END OF ASSIGNMENT 5
# ==========================================================
