---
title: "Algorithms and Data Structures"
permalink: /algorithms/
layout: single
author_profile: true
---

## CS 370 – Treasure Hunt AI

### Project Overview

The Treasure Hunt AI project was originally developed in
February 2026 during CS 370: Current and Emerging Trends
in Computer Science at Southern New Hampshire University.

The project uses artificial intelligence and reinforcement
learning to train an intelligent pirate agent to navigate
an 8x8 maze and locate hidden treasure. The original
implementation utilizes deep Q-learning (DQN), allowing
the agent to learn through exploration, experience, and
a reward-based system.

This artifact was selected for the Algorithms and Data
Structures category of my CS 499 capstone because it
demonstrates my ability to implement, evaluate, and compare
algorithms while utilizing appropriate data structures to
solve computational problems.

### Technologies Used

| Technology | Purpose |
|---|---|
| Python | Algorithm implementation and application logic |
| Jupyter Notebook | Interactive development and testing |
| TensorFlow | Machine learning and neural network training |
| Keras | Neural network development |
| NumPy | Numerical computation and matrix operations |
| Matplotlib | Maze and algorithm visualization |
| Pandas | Performance data organization |
| Python Collections | Queue-based graph traversal |

### Original Artifact

The original Treasure Hunt AI project utilizes deep
Q-learning to train an intelligent agent to navigate
a maze and locate treasure.

The agent learns through repeated interactions with
its environment, receiving rewards or penalties based
on its actions. Through training, the agent develops
a strategy for navigating the maze.

#### Original Features

- Deep Q-learning implementation
- Neural network training
- Experience replay
- Reward-based reinforcement learning
- Exploration and exploitation
- Target neural network
- Maze environment represented by an 8x8 matrix
- Maze visualization
- Agent completion testing

#### Opportunities for Improvement

Although the original implementation demonstrates the
capabilities of reinforcement learning, it does not
provide a direct comparison with traditional pathfinding
algorithms.

During my capstone, I identified the following
opportunities for improvement:

- Implement a breadth-first search algorithm.
- Determine the shortest path to the treasure.
- Utilize efficient data structures for graph traversal.
- Compare traditional pathfinding with deep Q-learning.
- Measure algorithm execution time.
- Compare the number of moves required to reach the treasure.
- Evaluate algorithm success rates.
- Improve modularity and code maintainability.

These opportunities established the foundation for my
algorithms and data structures enhancement.

[View Original Source Code](https://github.com/Carl32623/Carl32623.github.io/tree/master/artifacts/algorithms/original){: .btn .btn--primary}

### Artifact Enhancements

#### Breadth-First Search (BFS)

The primary enhancement implemented during my CS 499
capstone was the addition of a breadth-first search
(BFS) algorithm and a performance comparison between
BFS and the original deep Q-learning agent.

Breadth-first search systematically explores neighboring
maze cells before progressing to the next level of
the search. Because each movement within the maze has
an equal cost, BFS guarantees the shortest available
path to the treasure when a valid path exists.

The original deep Q-learning implementation was
preserved, allowing both algorithms to be evaluated
within the same maze environment.

#### Data Structures Implemented

| Data Structure | Purpose |
|---|---|
| Queue (deque) | Manages cells awaiting exploration using FIFO ordering |
| Set | Tracks visited cells and prevents redundant exploration |
| Dictionary | Stores parent cells for path reconstruction |
| List | Stores the reconstructed shortest path |
| Tuple | Represents maze cell coordinates |
| NumPy Array | Represents the maze environment |

#### Algorithm Complexity

Breadth-first search has the following theoretical
time and space complexities:

| Complexity | Big O | Description |
|---|---|---|
| Time | O(V + E) | Processes vertices and their connecting edges |
| Space | O(V) | Stores queued cells, visited cells, and parent relationships |

In this implementation, vertices represent accessible
maze cells, while edges represent valid movements
between neighboring cells.

#### Algorithm Performance Evaluation

A separate Python module was developed to evaluate
and compare the performance of breadth-first search
and deep Q-learning.

The evaluation measures:

- Successful treasure retrieval
- Number of moves required
- Algorithm execution time
- Path taken through the maze

These measurements provide a foundation for evaluating
the advantages and limitations of each approach.

#### Algorithm Comparison

| Breadth-First Search | Deep Q-Learning |
|---|---|
| Traditional graph traversal algorithm | Reinforcement learning algorithm |
| No model training required | Requires neural network training |
| Guarantees the shortest path in an unweighted maze | Does not guarantee the shortest path |
| Uses queues, sets, and dictionaries | Uses neural networks and experience replay |
| Deterministic search process | Learns a navigation strategy through experience |

#### Skills Demonstrated

- Algorithm design and implementation
- Graph traversal
- Data structure selection
- Computational complexity analysis
- Reinforcement learning
- Algorithm performance evaluation
- Modular software development
- Python programming
- Functional testing
- Technical documentation

#### Benefits of the Enhancement

- Provides a shortest-path benchmark
- Enables comparison between traditional and AI-based algorithms
- Demonstrates practical applications of data structures
- Supports quantitative algorithm evaluation
- Improves code modularity and maintainability
- Preserves the original reinforcement learning implementation

[View Enhanced Source Code](https://github.com/Carl32623/Carl32623.github.io/tree/master/artifacts/algorithms/enhanced){: .btn .btn--primary}

### Algorithm Performance and Results

*Algorithm comparison results coming soon.*

### Application Screenshots

*Algorithm visualizations coming soon.*

### Artifact Narrative

*Artifact narrative coming soon.*

### Source Code

Both versions of the Treasure Hunt AI project are
available for review through my GitHub repository.

| Artifact | Description | Source Code |
|---|---|---|
| Original | Original CS 370 deep Q-learning implementation | [View Source Code](https://github.com/Carl32623/Carl32623.github.io/tree/master/artifacts/algorithms/original) |
| Enhanced | CS 499 implementation with BFS and algorithm comparison | [View Source Code](https://github.com/Carl32623/Carl32623.github.io/tree/master/artifacts/algorithms/enhanced) |