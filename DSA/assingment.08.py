
# ==========================================================
# Assignment 8: Graphs - Representation and Traversal
# File: assignment_08.py
# ==========================================================

# AIM:
# Implement directed and undirected graphs using
# adjacency lists and adjacency matrices.
# Perform BFS, DFS and shortest path operations.


# ==========================================================
# SOFTWARE AND INSTALLATION REQUIREMENTS
# ==========================================================

# 1. Install Python 3:
#    https://www.python.org/downloads/
#
# 2. Install Visual Studio Code.
#
# 3. Install the Python extension by Microsoft.
#
# 4. This program uses the collections module.
#
#    collections is a built-in Python module.
#    No external package installation is required.
#
# 5. Verify Python installation:
#
#    python --version
#
# 6. Create a file named assignment_08.py.
#
# 7. Copy this program into the file.
#
# 8. Save the file using Ctrl + S.
#
# 9. Open the VS Code terminal and execute:
#
#    python assignment_08.py
#
# 10. No keyboard input is required.
#     The program uses predefined vertices and edges.


# ==========================================================
# PART 1: IMPORT REQUIRED MODULE
# ==========================================================

# deque stands for Double-Ended Queue.
#
# It provides efficient insertion and removal
# from both ends of a queue.
#
# append()   - Insert an element at the end.
# popleft()  - Remove an element from the beginning.
#
# BFS uses a queue to visit vertices level by level.

from collections import deque


# ==========================================================
# PART 2: CREATE GRAPH CLASS
# ==========================================================

class Graph:

    def __init__(self, vertices, directed=False):

        # Convert the supplied vertices into a list.
        #
        # Example:
        # "ABCDEF" becomes
        # ['A', 'B', 'C', 'D', 'E', 'F']

        self.vertices = list(vertices)

        # False represents an undirected graph.
        # True represents a directed graph.

        self.directed = directed

        # Create an empty adjacency list for each vertex.
        #
        # Example:
        # {
        #     'A': [],
        #     'B': [],
        #     'C': []
        # }

        self.adj = {
            v: [] for v in self.vertices
        }


    # ======================================================
    # PART 3: ADD EDGE
    # ======================================================

    def add_edge(self, u, v):

        # Add an edge from vertex u to vertex v.
        #
        # Check whether the edge already exists
        # to prevent duplicate connections.

        if v not in self.adj[u]:

            self.adj[u].append(v)

        # For an undirected graph, connections
        # work in both directions.
        #
        # If A is connected to B,
        # B must also be connected to A.

        if not self.directed and u not in self.adj[v]:

            self.adj[v].append(u)


    # ======================================================
    # PART 4: CREATE ADJACENCY MATRIX
    # ======================================================

    def adjacency_matrix(self):

        # Assign a numerical index to every vertex.
        #
        # Example:
        # A = 0
        # B = 1
        # C = 2

        index = {
            v: i
            for i, v in enumerate(self.vertices)
        }

        # Calculate the total number of vertices.

        n = len(self.vertices)

        # Create an n x n matrix filled with zeros.
        #
        # 0 means no edge exists.
        # 1 means an edge exists.

        matrix = [
            [0] * n for _ in range(n)
        ]

        # Visit every vertex.

        for u in self.vertices:

            # Visit every connected neighbour.

            for v in self.adj[u]:

                # Mark the connection in the matrix.

                matrix[index[u]][index[v]] = 1

        return matrix


    # ======================================================
    # PART 5: DISPLAY GRAPH
    # ======================================================

    def show(self):

        # Display the adjacency list.

        print("Adjacency list:")

        for v in self.vertices:

            print(f" {v} : {self.adj[v]}")

        # Display the adjacency matrix.

        print("Adjacency matrix:")

        # Display column headings.

        print("    " + " ".join(self.vertices))

        # zip() combines each vertex with
        # its corresponding matrix row.

        for v, row in zip(
            self.vertices,
            self.adjacency_matrix()
        ):

            # Convert numerical values into strings
            # before joining them.

            print(
                f" {v} " + " ".join(map(str, row))
            )


    # ======================================================
    # PART 6: BREADTH-FIRST SEARCH (BFS)
    # ======================================================

    # BFS visits vertices level by level.
    #
    # It uses a queue.
    #
    # Queue follows FIFO:
    # First In, First Out.

    def bfs(self, start):

        # Store already visited vertices.
        #
        # A set prevents duplicate visits.

        visited = {start}

        # Store the traversal result.

        order = []

        # Initialize the queue with the starting vertex.

        queue = deque([start])

        # Continue until the queue becomes empty.

        while queue:

            # Remove the first vertex from the queue.

            u = queue.popleft()

            # Add it to the traversal result.

            order.append(u)

            # Visit all neighbouring vertices.

            for v in self.adj[u]:

                # Process only unvisited vertices.

                if v not in visited:

                    # Mark the vertex as visited
                    # before inserting it into the queue.

                    visited.add(v)

                    # Add the neighbour to the queue.

                    queue.append(v)

        return order


    # ======================================================
    # PART 7: DEPTH-FIRST SEARCH (DFS)
    # ======================================================

    # DFS explores one branch as deeply as possible
    # before returning to explore another branch.
    #
    # This implementation uses recursion.

    def dfs(self, start, visited=None):

        # Create an empty visited set
        # during the first function call.

        if visited is None:

            visited = set()

        # Mark the current vertex as visited.

        visited.add(start)

        # Add the current vertex to the result.

        order = [start]

        # Explore every neighbouring vertex.

        for v in self.adj[start]:

            # Recursively visit unvisited neighbours.

            if v not in visited:

                order += self.dfs(v, visited)

        return order


    # ======================================================
    # PART 8: FIND SHORTEST PATH USING BFS
    # ======================================================

    # BFS finds the path containing the fewest edges
    # in an unweighted graph.
    #
    # The parent dictionary records how each
    # vertex was reached.

    def shortest_path(self, start, goal):

        # The starting vertex has no parent.

        parent = {start: None}

        # Initialize the BFS queue.

        queue = deque([start])

        while queue:

            # Remove the first vertex.

            u = queue.popleft()

            # Check whether the destination is reached.

            if u == goal:

                # Store the shortest path.

                path = []

                # Follow parent references backwards
                # from the destination to the start.

                while u is not None:

                    path.append(u)

                    u = parent[u]

                # Reverse the path to obtain
                # the correct start-to-goal order.

                return path[::-1]

            # Explore neighbouring vertices.

            for v in self.adj[u]:

                # A vertex already present in parent
                # has already been discovered.

                if v not in parent:

                    # Record how the vertex was reached.

                    parent[v] = u

                    # Add the vertex to the queue.

                    queue.append(v)

        # Return None if no path exists.

        return None


# ==========================================================
# PART 9: DEFINE GRAPH EDGES
# ==========================================================

# Each tuple represents a connection
# between two vertices.
#
# Example:
# ("A", "B") represents an edge from A to B.

edges = [

    ("A", "B"),

    ("A", "C"),

    ("B", "D"),

    ("B", "E"),

    ("C", "F"),

    ("E", "F")

]


# ==========================================================
# PART 10: CREATE UNDIRECTED GRAPH
# ==========================================================

print("=== Undirected graph ===")

# Create a graph containing six vertices.
#
# directed=False is the default value.

g = Graph("ABCDEF")

# Add every edge to the graph.

for u, v in edges:

    g.add_edge(u, v)

# Display adjacency list and adjacency matrix.

g.show()


# ==========================================================
# PART 11: BFS AND DFS ON UNDIRECTED GRAPH
# ==========================================================

# Perform BFS starting from vertex A.

print(
    "BFS from A :",
    " -> ".join(g.bfs("A"))
)

# Perform DFS starting from vertex A.

print(
    "DFS from A :",
    " -> ".join(g.dfs("A"))
)


# ==========================================================
# PART 12: SHORTEST PATH
# ==========================================================

# Find the shortest path from A to F.

print(
    "Shortest path A to F:",
    " -> ".join(g.shortest_path("A", "F"))
)


# ==========================================================
# PART 13: CALCULATE DEGREE
# ==========================================================

# Degree of a vertex in this undirected graph
# is the number of connected neighbours.

print(
    "Degrees    :",
    {
        v: len(g.adj[v])
        for v in g.vertices
    }
)


# ==========================================================
# PART 14: CREATE DIRECTED GRAPH
# ==========================================================

print("\n=== Directed graph ===")

# directed=True means every edge
# has a specific direction.

d = Graph("ABCDEF", directed=True)

# Add all edges.

for u, v in edges:

    d.add_edge(u, v)

# Display the directed graph.

d.show()


# ==========================================================
# PART 15: BFS AND DFS ON DIRECTED GRAPH
# ==========================================================

print(
    "BFS from A :",
    " -> ".join(d.bfs("A"))
)

print(
    "DFS from A :",
    " -> ".join(d.dfs("A"))
)


# ==========================================================
# PART 16: CALCULATE OUT-DEGREE
# ==========================================================

# Out-degree means the number of edges
# leaving a vertex.

print(
    "Out-degree :",
    {
        v: len(d.adj[v])
        for v in d.vertices
    }
)


# ==========================================================
# PART 17: CALCULATE IN-DEGREE
# ==========================================================

# In-degree means the number of edges
# entering a vertex.
#
# Check every adjacency list to count
# how many vertices connect to vertex v.

print(
    "In-degree :",
    {
        v: sum(
            v in d.adj[u]
            for u in d.vertices
        )
        for v in d.vertices
    }
)


# ==========================================================
# PART 18: CHECK UNREACHABLE PATH
# ==========================================================

# Attempt to find a path from F to A.
#
# In this directed graph, F has no outgoing edges.
#
# Therefore, no path exists from F to A.

print(
    "Path F to A:",
    d.shortest_path("F", "A") or "No path"
)


# ==========================================================
# END OF ASSIGNMENT 8
# ==========================================================
