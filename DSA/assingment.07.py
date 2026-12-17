
# ==========================================================
# Assignment 7: Binary Search Tree and AVL Tree
# File: assignment_07.py
# ==========================================================

# AIM:
# Implement a Binary Search Tree and a self-balancing
# AVL tree using linked-node representation.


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
# 6. Create a file named assignment_07.py.
#
# 7. Copy this program into the file.
#
# 8. Save the file using Ctrl + S.
#
# 9. Open the VS Code terminal and execute:
#
#    python assignment_07.py
#
# 10. No keyboard input is required.
#     The program uses predefined values.


# ==========================================================
# PART 1: CREATE NODE CLASS
# ==========================================================

# Each tree node contains four properties:
#
# key    - Value stored inside the node.
# left   - Reference to the left child.
# right  - Reference to the right child.
# height - Height of the node, used by the AVL tree.

class Node:

    def __init__(self, key):

        self.key = key

        # Initially, the node has no children.

        self.left = None
        self.right = None

        # A newly created leaf node has height 1.

        self.height = 1


# ==========================================================
# PART 2: BINARY SEARCH TREE INSERTION
# ==========================================================

# BST follows two important rules:
#
# Smaller values belong to the left subtree.
# Larger values belong to the right subtree.
#
# Duplicate values are ignored.

def bst_insert(root, key):

    # Base case:
    # If the current position is empty,
    # create and return a new node.

    if root is None:

        return Node(key)

    # If the new value is smaller,
    # recursively insert into the left subtree.

    if key < root.key:

        root.left = bst_insert(root.left, key)

    # If the new value is larger,
    # recursively insert into the right subtree.

    elif key > root.key:

        root.right = bst_insert(root.right, key)

    # Return the root of the updated tree.

    return root


# ==========================================================
# PART 3: SEARCH ELEMENT IN BST
# ==========================================================

def search(root, key):

    # Store all visited nodes.

    path = []

    # Continue until the element is found
    # or an empty position is reached.

    while root:

        # Record the current node.

        path.append(root.key)

        # Check whether the required value is found.

        if key == root.key:

            return True, path

        # Move left for smaller values.
        # Move right for larger values.

        root = root.left if key < root.key else root.right

    # Return False when the element does not exist.

    return False, path


# ==========================================================
# PART 4: FIND MINIMUM NODE
# ==========================================================

# The smallest value in a BST is located
# at the leftmost node.

def min_node(root):

    # Keep moving towards the left child.

    while root.left:

        root = root.left

    return root


# ==========================================================
# PART 5: DELETE NODE FROM BST
# ==========================================================

# BST deletion has three cases:
#
# Case 1: Node has no children.
# Case 2: Node has one child.
# Case 3: Node has two children.

def bst_delete(root, key):

    # Base case:
    # The required element does not exist.

    if root is None:

        return None

    # Search in the left subtree.

    if key < root.key:

        root.left = bst_delete(root.left, key)

    # Search in the right subtree.

    elif key > root.key:

        root.right = bst_delete(root.right, key)

    # The required node has been found.

    else:

        # CASE 1 AND CASE 2:
        #
        # If the left child does not exist,
        # return the right child.
        #
        # For a leaf node, this returns None.

        if root.left is None:

            return root.right

        # If the right child does not exist,
        # return the left child.

        if root.right is None:

            return root.left

        # CASE 3:
        # The node has two children.
        #
        # Find the smallest node in the right subtree.
        # This is called the inorder successor.

        successor = min_node(root.right)

        # Replace the current node's value
        # with the successor's value.

        root.key = successor.key

        # Delete the original successor node.

        root.right = bst_delete(
            root.right,
            successor.key
        )

    return root


# ==========================================================
# PART 6: INORDER TRAVERSAL
# ==========================================================

# Traversal order:
#
# Left -> Root -> Right
#
# Inorder traversal of a BST returns
# elements in ascending order.

def inorder(r):

    return (
        inorder(r.left)
        + [r.key]
        + inorder(r.right)
        if r else []
    )


# ==========================================================
# PART 7: PREORDER TRAVERSAL
# ==========================================================

# Traversal order:
#
# Root -> Left -> Right

def preorder(r):

    return (
        [r.key]
        + preorder(r.left)
        + preorder(r.right)
        if r else []
    )


# ==========================================================
# PART 8: POSTORDER TRAVERSAL
# ==========================================================

# Traversal order:
#
# Left -> Right -> Root

def postorder(r):

    return (
        postorder(r.left)
        + postorder(r.right)
        + [r.key]
        if r else []
    )


# ==========================================================
# PART 9: LEVEL-ORDER TRAVERSAL
# ==========================================================

# Level-order traversal visits nodes level by level.
#
# It uses a queue and follows the FIFO principle.
#
# This is also called Breadth-First Search (BFS).

def level_order(r):

    # Add the root node if it exists.

    queue = [r] if r else []

    # Store the traversal result.

    result = []

    while queue:

        # Remove the first node from the queue.

        node = queue.pop(0)

        # Store the node's value.

        result.append(node.key)

        # Add existing children to the queue.

        queue += [
            c for c in (node.left, node.right)
            if c
        ]

    return result


# ==========================================================
# PART 10: DISPLAY TREE STRUCTURE
# ==========================================================

def show(r, prefix="", label="Root"):

    if r:

        # Display the current node.

        print(f"{prefix}{label}: {r.key}")

        # Display the left subtree.

        show(r.left, prefix + "     ", "L")

        # Display the right subtree.

        show(r.right, prefix + "     ", "R")


# ==========================================================
# PART 11: AVL TREE HEIGHT
# ==========================================================

# AVL is a self-balancing Binary Search Tree.
#
# It maintains the height difference between
# the left and right subtrees.

def height(n):

    # An empty subtree has height 0.

    return n.height if n else 0


# ==========================================================
# PART 12: UPDATE NODE HEIGHT
# ==========================================================

# Height of a node:
#
# 1 + maximum height of its children.

def update(n):

    n.height = 1 + max(
        height(n.left),
        height(n.right)
    )


# ==========================================================
# PART 13: CALCULATE BALANCE FACTOR
# ==========================================================

# Balance Factor =
# Height of left subtree - Height of right subtree
#
# Valid AVL balance factors:
#
# -1 = Right subtree is taller.
#  0 = Both subtrees have equal height.
# +1 = Left subtree is taller.
#
# A value outside this range requires rebalancing.

def balance(n):

    return (
        height(n.left) - height(n.right)
        if n else 0
    )


# ==========================================================
# PART 14: RIGHT ROTATION
# ==========================================================

# Right rotation corrects left-heavy imbalance.
#
# Before rotation:
#
#        y
#       /
#      x
#
# After rotation:
#
#      x
#       \
#        y

def rotate_right(y):

    # Store the left child.

    x = y.left

    # Transfer x's right subtree to y's left.
    # Make y the right child of x.

    y.left, x.right = x.right, y

    # Update the lower node first.

    update(y)

    # Update the new root.

    update(x)

    return x


# ==========================================================
# PART 15: LEFT ROTATION
# ==========================================================

# Left rotation corrects right-heavy imbalance.
#
# Before rotation:
#
#      x
#       \
#        y
#
# After rotation:
#
#        y
#       /
#      x

def rotate_left(x):

    # Store the right child.

    y = x.right

    # Transfer y's left subtree to x's right.
    # Make x the left child of y.

    x.right, y.left = y.left, x

    # Update the affected node heights.

    update(x)
    update(y)

    return y


# ==========================================================
# PART 16: REBALANCE AVL TREE
# ==========================================================

# Four types of imbalance:
#
# LL - Left Left
# RR - Right Right
# LR - Left Right
# RL - Right Left

def rebalance(node, log):

    # Recalculate the current node's height.

    update(node)

    # Calculate its balance factor.

    bf = balance(node)

    # ------------------------------------------------------
    # LEFT-HEAVY TREE
    # ------------------------------------------------------

    if bf > 1:

        # CASE 1: LL imbalance
        #
        # Perform one right rotation.

        if balance(node.left) >= 0:

            log.append(f"LL at {node.key}")

        # CASE 2: LR imbalance
        #
        # First rotate the left child towards the left.
        # Then rotate the current node towards the right.

        else:

            log.append(f"LR at {node.key}")

            node.left = rotate_left(node.left)

        return rotate_right(node)

    # ------------------------------------------------------
    # RIGHT-HEAVY TREE
    # ------------------------------------------------------

    if bf < -1:

        # CASE 3: RR imbalance
        #
        # Perform one left rotation.

        if balance(node.right) <= 0:

            log.append(f"RR at {node.key}")

        # CASE 4: RL imbalance
        #
        # First rotate the right child towards the right.
        # Then rotate the current node towards the left.

        else:

            log.append(f"RL at {node.key}")

            node.right = rotate_right(node.right)

        return rotate_left(node)

    # No rotation is required when the node is balanced.

    return node


# ==========================================================
# PART 17: AVL TREE INSERTION
# ==========================================================

def avl_insert(root, key, log):

    # Create a new node at an empty position.

    if root is None:

        return Node(key)

    # Insert smaller values into the left subtree.

    if key < root.key:

        root.left = avl_insert(
            root.left,
            key,
            log
        )

    # Insert larger values into the right subtree.

    elif key > root.key:

        root.right = avl_insert(
            root.right,
            key,
            log
        )

    # Ignore duplicate values.

    else:

        return root

    # Unlike a normal BST, AVL checks balance
    # after every insertion while recursion returns.

    return rebalance(root, log)


# ==========================================================
# PART 18: AVL TREE DELETION
# ==========================================================

def avl_delete(root, key, log):

    # Return None when the element is not found.

    if root is None:

        return None

    # Search the left subtree.

    if key < root.key:

        root.left = avl_delete(
            root.left,
            key,
            log
        )

    # Search the right subtree.

    elif key > root.key:

        root.right = avl_delete(
            root.right,
            key,
            log
        )

    # Required node found.

    else:

        # Handle leaf nodes and nodes with one child.

        if root.left is None:

            return root.right

        if root.right is None:

            return root.left

        # Handle nodes with two children.

        successor = min_node(root.right)

        root.key = successor.key

        root.right = avl_delete(
            root.right,
            successor.key,
            log
        )

    # Rebalance the tree after deletion.

    return rebalance(root, log)


# ==========================================================
# PART 19: TEST BINARY SEARCH TREE
# ==========================================================

print("--- Binary Search Tree ---")

# Initially, the tree is empty.

bst = None

# Insert predefined values into the BST.

for k in (50, 30, 70, 20, 40, 60, 80):

    bst = bst_insert(bst, k)

# Display the complete tree.

show(bst)


# ==========================================================
# PART 20: TEST TREE TRAVERSALS
# ==========================================================

print("Inorder     :", inorder(bst))

print("Preorder    :", preorder(bst))

print("Postorder   :", postorder(bst))

print("Level order:", level_order(bst))


# ==========================================================
# PART 21: TEST SEARCH OPERATION
# ==========================================================

# Search for an existing and a missing element.

for k in (60, 25):

    found, path = search(bst, k)

    print(
        f"Search {k}: "
        f"{'Found' if found else 'Not found'}, "
        f"path {path}"
    )


# ==========================================================
# PART 22: TEST THREE BST DELETION CASES
# ==========================================================

# Delete 20: Leaf node.
# Delete 30: Node with one child after deleting 20.
# Delete 50: Node with two children.

for k, case in (
    (20, "leaf"),
    (30, "one child"),
    (50, "two children")
):

    bst = bst_delete(bst, k)

    print(
        f"Delete {k} ({case}): "
        f"{inorder(bst)}"
    )

print("Tree after deletions:")

show(bst)


# ==========================================================
# PART 23: TEST AVL TREE INSERTION
# ==========================================================

print("\n--- AVL Tree: insertion ---")

# Initially, the AVL tree is empty.

avl = None

# Insert values that demonstrate AVL rotations.

for k in (30, 20, 10, 40, 50, 5, 8, 45):

    # Store rotations performed during this insertion.

    log = []

    avl = avl_insert(avl, k, log)

    # Display the rotation type, if any.

    print(
        f"Insert {k:>2}: "
        f"{', '.join(log) if log else 'no rotation'}"
    )

# Display the balanced AVL tree.

show(avl)

print("Inorder:", inorder(avl))


# ==========================================================
# PART 24: TEST AVL TREE DELETION
# ==========================================================

print("\n--- AVL Tree: deletion ---")

# Delete selected values and observe rebalancing.

for k in (30, 40, 20, 50):

    log = []

    avl = avl_delete(avl, k, log)

    print(
        f"Delete {k}: "
        f"{', '.join(log) if log else 'no rotation'}"
    )

# Display the final balanced tree.

show(avl)

print("Inorder:", inorder(avl))


# ==========================================================
# END OF ASSIGNMENT 7
# ==========================================================
