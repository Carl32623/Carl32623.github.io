---
title: "Software Design and Engineering"
permalink: /software-engineering/
layout: single
author_profile: true
---

## CS 360 – Inventory Management App

### Project Overview

The Inventory Management App was originally developed in
February 2025 during CS 360: Mobile Architecture and Programming
at Southern New Hampshire University.

The application is a vative Android mobile application designed
to help users manage inventory, track item quantities, and 
receive low-stock notifications. It utilizes Java for application 
logic, XML for user interface design, and SQLite for persistent
local data storage.

This artifact was sleected for the Software Design and Engineering
category of my CS 499 capstone becasuse it demonstrates my ability
to develope, maintain, evaluate, and enhance an existing software
application.

### Technologies Used

| Technology | Purpose |
|---|---|
| Java | Application logic and object-oriented programming |
| Android Studio | Integrated development environment |
| Android SDK 35 | Android application development |
| SQLite | Local database management |
| XML | User interface design |
| Gradle 8.10.2 | Build automation and dependency management |
| AndroidX | Android application libraries |
| Material Design | User interface components |
| ConstraintLayout | User interface layout management |

### Original Artifact

The original Inventory Management App was designed to provide
users with a mobile solution for managing inventory through
a local SQLite database.

#### Original Features

- User registration and authentication
- Inventory item management
- Item quantity tracking
- Persistent local database storage
- Low-stock notifications
- Android-based graphical user interface

#### Opportunities for Improvement

Although the original application provided its core inventory
management functionality, it lacked an efficient way for users
to locate specific inventory items. As the number of inventory
items increased, manually locating individual items could become
time-consuming.

During my capstone, I identified the following opportunities
for improvement:

- Implement real-time inventory searching.
- Support partial item-name matching.
- Provide case-insensitive search functionality.
- Improve inventory retrieval and display logic.
- Reduce redundant inventory loading.
- Improve database cursor management.
- Improve code readability and maintainability.

These opportunities established the foundation for my software
design and engineering enhancement.

[View Original Source Code](https://github.com/Carl32623/Carl32623.github.io/tree/master/artifacts/software-engineering/original){: .btn .btn--primary}

### Artifact Enhancements

#### Live Inventory Search

The primary enhancement implemented during my CS 499 capstone
was the addition of a live search feature to the Inventory
Management App.

The original application required users to manually browse
through their inventory to locate specific items. This approach
could become inefficient as the number of inventory items
increased.

The enhanced application introduces a search field that allows
users to filter inventory items in real time as they type.
This improvement makes locating specific inventory items
faster and more convenient while improving the overall
usability of the application.

#### Before and After Comparison

| Original Application | Enhanced Application |
|---|---|
| Manual inventory browsing | Real-time inventory searching |
| Users must locate items manually | Users can filter displayed items |
| No dedicated search functionality | Integrated search field |
| Less convenient for large inventories | Improved inventory accessibility |

#### Skills Demonstrated

- Java application development
- Android user interface design
- Event-driven programming
- Inventory data filtering
- Software maintenance and enhancement
- User experience improvement
- Functional testing
- Code documentation

#### Benefits of the Enhancement

- Improved application usability
- Reduced time spent locating inventory items
- More efficient inventory navigation
- Improved user experience
- Better support for larger inventories

[View Enhanced Source Code](https://github.com/Carl32623/Carl32623.github.io/tree/master/artifacts/software-engineering/enhanced){: .btn .btn--primary}

### Project Screenshots

*Screenshots coming soon.*

### Artifact Narrative

*Artifact narrative coming soon.*

### Source Code

Both versions of the Inventory Management App are available
for review through my GitHub repository.

| Artifact | Description | Source Code |
|---|---|---|
| Original | Original CS 360 application | [View Source Code](https://github.com/Carl32623/Carl32623.github.io/tree/master/artifacts/software-engineering/original) |
| Enhanced | CS 499 application with live inventory search | [View Source Code](https://github.com/Carl32623/Carl32623.github.io/tree/master/artifacts/software-engineering/enhanced) |
