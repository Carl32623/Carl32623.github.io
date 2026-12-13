# Algorithm performance evaluation for BFS and DQN.
# CS-499 Data Structures and Algorithms Enhancement.

# Carl LaLonde
# 11/28/2026

import time
from xml.parsers.expat import model
import numpy as np
from Pathfinder import bfs

def evaluate_bfs(qmaze, start):
    """
    Evaluate the performance of breadth-first search.
    """

    # Record the starting time.
    start_time = time.perf_counter()

    # Execute the BFS algorithm.
    path = bfs(qmaze, start)

    # Calculate the execution time.
    execution_time = time.perf_counter() - start_time

    # Determine whether the treasure was found.
    success = path is not None

    # Calculate the number of moves.
    moves = len(path) - 1 if success else None

    # Return the performance results.
    return {
        "algorithm": "BFS",
        "start": start,
        "success": success,
        "moves": moves,
        "execution_time": execution_time,
        "path":path
    }

def evaluate_dqn(model, qmaze, start, max_steps=None):
    """
    Evaluate the performance of the trained deep Q-learning agent.
    """

    # Reset the maze to the starting position.
    qmaze.reset(start)
    envstate = qmaze.observe()

    # Initialize performance tracking variables.
    steps = 0
    success = False
    path = [start]

    # Establish a maximum number of attempted moves.
    if max_steps is None:
        max_steps = qmaze.maze.size * 4

    # Record the starting time.
    start_time = time.perf_counter()

    while steps < max_steps:

        # Prepare the environment state for the neural network.
        state = np.asarray(envstate, dtype=np.float32)

        if state.ndim == 1:
            state = np.expand_dims(state, axis=0)

        # Retrieve the valid actions from the current position.
        valid_actions = qmaze.valid_actions()

        # End the evaluation if no valid movements are available.
        if not valid_actions:
            break

    # Predict the Q-values for each action.
        q_values = model(state, training=False).numpy()[0]

        # Mask invalid actions.
        masked_q = np.full_like(q_values, -np.inf, dtype=np.float32)

        for a in valid_actions:
            masked_q[a] = q_values[a]

        # Select the valid action with the highest Q-value.
        action = int(np.argmax(masked_q))

        # Execute the selected action.
        envstate, reward, game_status = qmaze.act(action)

        # Record the attempted move.
        steps += 1

        # Record the pirate's current position.
        row, col, _ = qmaze.state
        path.append((row, col))

        # Check if the treasure was reached.
        if game_status == "win": 
            success = True
            break

        elif game_status == "lose":
            break

    # Calculate the total execution time.
    execution_time = time.perf_counter() - start_time

    # Return the performance results.
    return {
        "algorithm": "DQN",
        "start": start,
        "success": success,
        "moves": steps,
        "execution_time": execution_time,
        "path": path
    }