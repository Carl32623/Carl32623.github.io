---
title: "Code Review"
permalink: /code-review/
layout: single
author_profile: true
---

### Overview

The purpose of this informal code review is to examine the original artifacts selected for my CS 499 Computer Science capstone, evaluate their existing functionality, identify opportunities for improvement, and explain the enhancements selected for each artifact.

The three artifacts represent the following categories of computer science:

- **Software Design and Engineering:** CS 360 – Inventory Management App
- **Algorithms and Data Structures:** CS 370 – Treasure Hunt AI
- **Databases:** CS 340 – Animal Rescue Dashboard

Each artifact was evaluated based on its functionality, code organization, maintainability, efficiency, reliability, and potential for improvement. The review also considers appropriate software development practices, security considerations, and alignment with the five CS 499 course outcomes.

The findings from this review established the foundation for the enhancements implemented throughout my capstone. These enhancements demonstrate my technical growth and ability to evaluate, maintain, and improve existing software applications.

### Software Design and Engineering

#### CS 360 – Inventory Management App

**Existing Functionality**

The original artifact is an Android inventory management application developed using Java, XML, and SQLite. The application allows users to create an account, log in, manage inventory records, track item quantities, and receive low-stock notifications.

**Code Analysis**

The application separates user interface components from database operations through Android activity classes, XML layout files, and a dedicated database component. The `ItemsActivity.java` class is responsible for displaying inventory records and handling user interactions within the inventory interface.

The original application provides functional inventory management capabilities. However, users must manually navigate the inventory list to locate specific items, which becomes increasingly inconvenient as the number of inventory records grows.

**Identified Opportunities for Improvement**

- Improve inventory navigation and usability.
- Introduce real-time inventory search functionality.
- Support partial and case-insensitive search queries.
- Provide meaningful feedback when no matching items are found.
- Maintain compatibility with existing inventory operations.
- Improve code readability and maintainability.

**Planned Enhancements**

The proposed enhancement is to implement a live inventory search feature that allows users to filter inventory records as they enter text into a search field.

This enhancement requires modifications to the inventory activity and its corresponding XML layout. The search functionality will update the displayed inventory records dynamically without modifying the underlying database records.

**Enhancement Justification**

Introducing live search functionality improves the user experience by reducing the effort required to locate specific inventory items. It also demonstrates the application of event-driven programming, user interface design, data filtering, and maintainable software development practices.

**Course Outcome Alignment**

This enhancement primarily supports course outcomes three and four through the design and implementation of a practical software solution using appropriate development techniques and tools.

### Algorithms and Data Structures

#### CS 370 – Treasure Hunt AI

**Existing Functionality**

The original artifact is a Python-based artificial intelligence application that uses deep reinforcement learning to navigate a maze and locate a treasure. The application implements a Deep Q-Network (DQN), allowing an intelligent agent to learn navigation strategies through repeated training episodes, rewards, and penalties.

**Code Analysis**

The original application separates maze management, experience replay, and neural network training into different components. The `TreasureMaze.py` file manages the maze environment, while `GameExperience.py` manages experience replay. The Jupyter Notebook contains the neural network implementation and training process.

Although the reinforcement learning approach successfully navigates the maze, it requires training before the agent can reliably locate the treasure. Additionally, the DQN approach does not inherently guarantee the shortest possible path.

**Identified Opportunities for Improvement**

- Implement an alternative pathfinding algorithm.
- Eliminate the training requirement for deterministic pathfinding.
- Guarantee the shortest path through an unweighted maze.
- Compare algorithm execution times and path lengths.
- Demonstrate practical applications of data structures.
- Maintain the original reinforcement learning functionality.

**Planned Enhancements**

The proposed enhancement is to implement a breadth-first search (BFS) algorithm as an alternative to the existing DQN implementation.

The BFS implementation will utilize a queue to manage unexplored positions, a set to track visited positions, and a dictionary to reconstruct the completed path.

Additional functionality will compare the two approaches based on successful maze completion, path length, and execution time.

**Enhancement Justification**

Breadth-first search guarantees the shortest path in an unweighted graph and has a time complexity of O(V + E), where V represents vertices and E represents edges.

Comparing BFS with deep reinforcement learning demonstrates the importance of selecting an appropriate algorithm based on problem requirements, computational efficiency, and expected results.

Rather than replacing the original artificial intelligence implementation, this enhancement provides an alternative solution and demonstrates the advantages and limitations of both approaches.

**Course Outcome Alignment**

This enhancement primarily supports course outcomes three and four through algorithm selection, analysis of computational trade-offs, implementation of appropriate data structures, and evaluation of alternative computing solutions.

### Databases

#### CS 340 – Animal Rescue Dashboard

**Existing Functionality**

The original artifact is an interactive animal rescue dashboard developed using Python, MongoDB, PyMongo, and Plotly Dash. The application retrieves animal shelter records from a MongoDB database and presents the information through an interactive data table, breed distribution chart, and geographic map.

Users can filter animal records using predefined rescue categories, including water rescue, mountain and wilderness rescue, and disaster or individual tracking.

**Code Analysis**

The original application separates database operations from the dashboard interface through a dedicated Python module named `PyMongo_Driver.py`. This module implements Create, Read, Update, and Delete (CRUD) operations through the `AnimalShelter` class.

Although the original database module provides functional CRUD operations, its read method offers limited control over document retrieval. Additionally, the dashboard lacks advanced database search capabilities, and its database connection depends on hardcoded credentials and the university's Apporto development environment.

**Identified Opportunities for Improvement**

- Implement advanced database search functionality.
- Support dynamic query construction.
- Retrieve distinct field values directly from MongoDB.
- Support database-level sorting and pagination.
- Implement field projection to control document retrieval.
- Remove hardcoded remote database credentials.
- Improve application portability and maintainability.
- Implement additional search input validation.

**Planned Enhancements**

The proposed enhancement is to expand the existing MongoDB driver and introduce advanced search functionality within the dashboard.

A dedicated `build_query()` method will dynamically construct MongoDB queries based on user-selected criteria, including animal type, breed, age range, sex, and outcome type.

A `get_distinct()` method will retrieve unique database values to populate search dropdown menus. The existing `read()` method will also be expanded to support sorting, record limits, record skipping, and field projection.

Additional enhancements will include transitioning to a local MongoDB development environment, validating age ranges, and displaying the number of matching records.

**Enhancement Justification**

These enhancements will provide users with greater flexibility when retrieving animal shelter records while improving the organization and reusability of database operations.

Separating dynamic query construction from the dashboard interface promotes modular software design and simplifies future maintenance. Expanding the database driver's retrieval capabilities also establishes a foundation for future scalability improvements.

Removing embedded remote database credentials reduces unnecessary exposure of connection information and improves application portability.

**Course Outcome Alignment**

This enhancement primarily supports course outcomes three and four through database query design, modular software development, and the application of appropriate database technologies. It also partially supports course outcome five through input validation and improved handling of database connection information.

### Course Outcome Alignment

The proposed enhancements across the three selected artifacts collectively demonstrate the knowledge, technical abilities, and professional skills developed throughout the Computer Science program.

#### Outcome 1 – Collaboration and Decision-Making

Although the artifacts were primarily developed and enhanced independently, the use of organized source code, modular design, technical documentation, and version control supports future collaboration. These practices allow other developers to understand, evaluate, maintain, and contribute to existing software applications.

#### Outcome 2 – Professional Communication

The code review, artifact narratives, technical documentation, and ePortfolio demonstrate my ability to communicate technical concepts to both technical and nontechnical audiences. Documenting the original functionality, identified limitations, and proposed enhancements provides a clear explanation of the reasoning behind my development decisions.

#### Outcome 3 – Design and Evaluation of Computing Solutions

Each artifact demonstrates the evaluation of an existing computing solution and the identification of opportunities for improvement. The inventory management application focuses on usability and software design, the Treasure Hunt AI project evaluates alternative pathfinding algorithms, and the Animal Rescue Dashboard improves database query construction and data retrieval.

#### Outcome 4 – Innovative Techniques, Skills, and Tools

The proposed enhancements utilize appropriate programming languages, algorithms, data structures, frameworks, and development tools. These include Java, Android Studio, Python, breadth-first search, deep reinforcement learning, MongoDB, PyMongo, Plotly Dash, and GitHub. Applying these technologies demonstrates my ability to develop practical solutions using established computer science principles.

#### Outcome 5 – Security Mindset

Security considerations include validating user input, handling exceptions, maintaining data integrity, and reducing the exposure of database connection information. Removing hardcoded remote database credentials from the Animal Rescue Dashboard and validating search criteria demonstrate aspects of defensive programming and security awareness. Additional security improvements remain opportunities for future development.

### Code Review Summary

The informal code review identified opportunities to improve the usability, efficiency, reliability, portability, and maintainability of the three selected artifacts. Each proposed enhancement builds upon existing functionality while demonstrating growth within its respective computer science category.

Together, these artifacts demonstrate my ability to evaluate existing software, identify technical limitations, select appropriate solutions, and apply computer science principles to practical development challenges.
