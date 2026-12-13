# Breadth-first search implementation for the Treasure Maze.
# CS-499 - Data Structures and Algorithms Enhancement.

# Carl LaLonde
# 11/28/2026

from collections import deque
from TreasureMaze import LEFT, UP, RIGHT, DOWN

# Map each ation to a change in row and column.
DIRECTIONS = {
    LEFT: (0, -1),
    UP: (-1, 0),
    RIGHT: (0, 1),
    DOWN: (1, 0)
}

def bfs(qmaze, start):
    """
    Find the shortest path from the starting position to the 
    treasure using breadth-first search.
    """

    target = qmaze.target

    # Initialize the queue with the starting position.
    queue = deque([start])

    # Track cells that have already been visited.
    visited = {start}

    # Track parent cells for path reconstruction.
    parents = {start: None}

    # Continue searching while there are cells in the queue.
    while queue:

        # Remove the first cell from the queue.
        current = queue.popleft()

        # Stop searching inf the treasure has been found.
        if current == target:
            break

        # Determine the valid movements from teh current cell.
        for action in qmaze.valid_actions(current):

            # Retrieve the coordinate changes for the action.
            dr, dc = DIRECTIONS[action]

            # Calculate the neighboring cell's coordinates.
            neighbor = (current[0] + dr, current[1] + dc)

            # Only visit cells that have not been already visited.
            if neighbor not in visited:

                # Mark the neighboring cell as visited.
                visited.add(neighbor)

                # Record the parent of the neighboring cell.
                parents[neighbor] = current

                # Add the neighboring cell to the queue.
                queue.append(neighbor)

    # Return None if no path exists.
    if target not in parents:
        return None

    # Reconstruct the shortest path from the target to the start.
    path = []
    current = target

    while current is not None:
        path.append(current)
        current = parents[current]

    # Reverse the path so it begins at the starting position.
    path.reverse()
    return path

