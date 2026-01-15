"""Utility functions for creating and printing 2D maps."""

def make_map(n):
    """Creates an n x n 2D list (map) initialized with zeros."""
    rows = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(0)
        rows.append(row)
    return rows


def print_map(m):
    """Prints the 2D list (map) in a formatted way."""
    n = len(m)
    for i in range(n):
        for j in range(n):
            print(f"{m[i][j]:>2} ", end="")
        print("")
