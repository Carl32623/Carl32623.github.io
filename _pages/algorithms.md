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

#### Testing Methodology

Both algorithms were evaluated using the same 8x8
maze environment, starting position, and target
location.

The evaluation compared successful treasure retrieval,
the number of moves required, and algorithm execution
time.

#### Performance Results

| Performance Metric | BFS | DQN |
|---|---|---|
| Starting position | (0, 0) | (0, 0) |
| Target position | (7, 7) | (7, 7) |
| Treasure reached | Yes | Yes |
| Number of moves | 24 | 24 |
| Execution time | 0.0740 ms | 35.6296 ms |
| Training required | No | Yes |
| Training time | N/A | 102.2 seconds |
| Shortest path achieved | Yes | Yes |
| Shortest path guaranteed | Yes | No |

#### Performance Analysis

Both algorithms successfully located the treasure
in 24 moves, although they followed different paths
through the maze.

Breadth-first search completed its evaluation
approximately 481 times faster than the trained
deep Q-learning agent in this recorded test.

The DQN model reached a reported training win rate
of 100% at epoch 245 and successfully passed its
completion check.

#### Evaluation and Trade-Offs

The results demonstrate that breadth-first search
is an efficient solution for finding the shortest
path within a known, unweighted maze.

Deep Q-learning, in contrast, demonstrates the
ability of an intelligent agent to develop a
navigation strategy through experience and
reinforcement learning.

This comparison reinforced the importance of
selecting algorithms based on problem requirements,
computational costs, and the characteristics of
the environment.

Execution times represent a single recorded test
and may vary depending on hardware, software,
and execution conditions. DQN evaluation time
does not include neural network training time.

### Algorithm Visualizations

<p>
The following visualizations demonstrate the original maze
environment, the paths taken by both algorithms, and their
recorded execution results.
</p>

<h4>Original Maze Environment</h4>

<div style="text-align: center;">
  <img src="{{ '/assets/images/algorithms/original-maze.png' | relative_url }}"
       alt="Original 8x8 treasure maze environment"
       style="width: 100%; max-width: 350px; border: 1px solid #888; border-radius: 8px;">
  <p><strong>Figure 1: Original Maze Environment</strong></p>
  <p style="font-size: 0.85em;">
    The original 8x8 maze environment used to train and
    evaluate the intelligent pirate agent.
  </p>
</div>

<h4>Algorithm Path Comparison</h4>

<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 25px;">

  <div style="text-align: center;">
    <img src="{{ '/assets/images/algorithms/bfs-maze.png' | relative_url }}"
         alt="Breadth-first search shortest path through the maze"
         style="width: 100%; max-width: 350px; border: 1px solid #888; border-radius: 8px;">
    <p><strong>Figure 2: Breadth-First Search</strong></p>
    <p style="font-size: 0.85em;">
      BFS identifies a shortest path through the maze,
      reaching the treasure in 24 moves.
    </p>
  </div>

  <div style="text-align: center;">
    <img src="{{ '/assets/images/algorithms/dqn-maze.png' | relative_url }}"
         alt="Deep Q-learning agent navigation through the maze"
         style="width: 100%; max-width: 350px; border: 1px solid #888; border-radius: 8px;">
    <p><strong>Figure 3: Deep Q-Learning</strong></p>
    <p style="font-size: 0.85em;">
      The trained DQN agent successfully navigates the
      maze and reaches the treasure in 24 moves.
    </p>
  </div>

</div>

<h4>Algorithm Execution Results</h4>

<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 25px;">

  <div style="text-align: center;">
    <a href="{{ '/assets/images/algorithms/bfs-execution.png' | relative_url }}">
      <img src="{{ '/assets/images/algorithms/bfs-execution.png' | relative_url }}"
           alt="Breadth-first search execution results"
           style="width: 100%; border: 1px solid #888; border-radius: 8px;">
    </a>
    <p><strong>Figure 4: BFS Execution Results</strong></p>
    <p style="font-size: 0.85em;">
      Recorded BFS execution results, including
      successful treasure retrieval and execution time.
    </p>
  </div>

  <div style="text-align: center;">
    <a href="{{ '/assets/images/algorithms/dqn-execution.png' | relative_url }}">
      <img src="{{ '/assets/images/algorithms/dqn-execution.png' | relative_url }}"
           alt="Deep Q-learning execution results"
           style="width: 100%; border: 1px solid #888; border-radius: 8px;">
    </a>
    <p><strong>Figure 5: DQN Execution Results</strong></p>
    <p style="font-size: 0.85em;">
      Recorded execution results for the trained
      deep Q-learning agent.
    </p>
  </div>

</div>

<p style="font-size: 0.85em; text-align: center;">
Click either execution results image to view it at full size.
</p>

<p>
These visualizations demonstrate how two different algorithmic
approaches can successfully solve the same computational problem
while exhibiting different execution costs and characteristics.
</p>

### Artifact Narrative

The Treasure Hunt AI project was originally developed in February 2026 during CS 370: Current and Emerging Trends in Computer Science. I selected this artifact because it demonstrates my skills in Python programming, artificial intelligence, algorithm development, and problem-solving. It also provided an opportunity to expand my understanding of traditional algorithms and compare them with machine learning techniques.

For this enhancement, I implemented a breadth-first search algorithm and developed a method for comparing its performance against the original deep Q-learning agent. This enhancement demonstrates my ability to select appropriate data structures, implement graph traversal algorithms, evaluate computational efficiency, and develop modular software.

One of the challenges I encountered was developing a fair comparison between two fundamentally different approaches to solving the same problem. Evaluating execution times, movement counts, and successful treasure retrieval helped me understand the importance of algorithm selection and computational trade-offs. Although both algorithms successfully reached the treasure in the same number of moves, BFS required significantly less execution time in the recorded test. This experience reinforced that more complex solutions are not necessarily more effective and that algorithm selection should depend on the requirements of the problem. Feedback obtained through testing helped me evaluate the effectiveness of both approaches.

This enhancement primarily addressed Course Outcomes Three and Four by evaluating different computing solutions, considering design trade-offs, and applying appropriate algorithms and data structures. Course Outcome Two was partially addressed through technical documentation, performance comparisons, and visualizations. Course Outcomes One and Five, related to collaboration and security, were not directly addressed. Overall, this enhancement strengthened my understanding of algorithm efficiency, data structure selection, and evidence-based software development decisions.

### Source Code

Both versions of the Treasure Hunt AI project are
available for review through my GitHub repository.

| Artifact | Description | Source Code |
|---|---|---|
| Original | Original CS 370 deep Q-learning implementation | [View Source Code](https://github.com/Carl32623/Carl32623.github.io/tree/master/artifacts/algorithms/original) |
| Enhanced | CS 499 implementation with BFS and algorithm comparison | [View Source Code](https://github.com/Carl32623/Carl32623.github.io/tree/master/artifacts/algorithms/enhanced) |