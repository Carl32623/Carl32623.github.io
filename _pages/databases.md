---
title: "Databases"
permalink: /databases/
layout: single
author_profile: true
---

## CS 340 – Animal Rescue Dashboard

### Project Overview

The Animal Rescue Dashboard was originally developed during
July and August 2025 as part of CS 340: Client/Server
Development at Southern New Hampshire University.

The application is an interactive dashboard designed for
Grazioso Salvare, a fictional organization that identifies
shelter animals suitable for search and rescue training.

The application utilizes Python for application logic,
MongoDB for database management, PyMongo for database
interaction, and Plotly Dash for interactive data
visualization.

This artifact was selected for the Databases category of
my CS 499 capstone because it demonstrates my ability to
develop database-driven applications, construct database
queries, retrieve and filter data, and integrate database
operations with an interactive user interface.

### Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application logic and database integration |
| MongoDB | NoSQL document database management |
| PyMongo | Python-based MongoDB interaction |
| MongoDB Compass | Database management and inspection |
| Plotly Dash | Interactive dashboard development |
| Plotly | Data visualization |
| Dash Leaflet | Interactive geographic mapping |
| Pandas | Data processing and manipulation |
| Jupyter Notebook | Application development and execution |
| CSV | Animal shelter dataset storage |

### Original Artifact

The original Animal Rescue Dashboard was designed to
provide users with an interactive interface for retrieving,
filtering, and visualizing animal shelter records stored
in a MongoDB database.

#### Original Features

- MongoDB database integration
- Create, Read, Update, and Delete (CRUD) operations
- Predefined rescue category filters
- Interactive animal records table
- Geographic visualization of animal locations
- Interactive charts
- Python-based database abstraction module

#### Opportunities for Improvement

Although the original application provided functional
database integration and predefined filtering capabilities,
it offered limited flexibility when searching for animals
with specific characteristics.

Additionally, the original application relied on a
hardcoded database connection associated with the
university's Apporto development environment.

During my capstone, I identified the following
opportunities for improvement:

- Remove hardcoded remote database credentials.
- Support a local MongoDB development environment.
- Implement dynamic database query construction.
- Introduce advanced search and filtering capabilities.
- Retrieve unique field values directly from MongoDB.
- Support database-level sorting and pagination.
- Implement field projection.
- Improve application portability and maintainability.

These opportunities established the foundation for my
database enhancement.

[View Original Source Code](https://github.com/Carl32623/Carl32623.github.io/tree/master/artifacts/databases/original){: .btn .btn--primary}

### Artifact Enhancements

#### Advanced Search and Filtering

The primary enhancement implemented during my CS 499
capstone was the addition of advanced database search
and filtering functionality.

The original application relied on predefined rescue
categories, limiting the user's ability to search for
animals with specific characteristics.

The enhanced application allows users to customize
their searches using the following criteria:

- Animal type
- Breed
- Minimum age
- Maximum age
- Sex
- Outcome type

These search criteria can be combined with the existing
rescue category filters to provide more precise
database results.

#### Dynamic Query Construction

A dedicated `build_query()` method was introduced into
the MongoDB driver to dynamically construct queries
based on user-selected search criteria.

This approach improves code reusability and
maintainability by separating database query
construction from the dashboard interface.

#### Dynamic Dropdown Options

The enhanced database driver includes a `get_distinct()`
method that retrieves unique field values directly
from MongoDB.

This allows dropdown menus to be populated using
existing database records rather than relying on
hardcoded values. Breed options are also updated
based on the selected animal type.

#### Enhanced Database Retrieval

The original `read()` method was expanded to support
additional database operations, including:

- Database-level sorting
- Record limits
- Record skipping for pagination
- Field projection

These capabilities provide greater flexibility when
retrieving documents from MongoDB and establish a
foundation for more scalable database applications.

#### Database Portability

The original application depended on a hardcoded
connection to the university's Apporto environment.

The enhanced application connects to a local MongoDB
server, removing embedded remote database credentials
and allowing the application to operate independently
of the university's development environment.

#### Before and After Comparison

| Original Application | Enhanced Application |
|---|---|
| Predefined rescue filters | Advanced customizable search filters |
| Manually constructed queries | Dynamic query construction |
| Hardcoded remote connection | Local MongoDB connection |
| Basic document retrieval | Expanded document retrieval capabilities |
| No field projection support | Selective field retrieval |
| No database-level pagination support | Pagination support within the database driver |
| Limited search flexibility | Combined search criteria |
| Limited search feedback | Matching record count |
| University-dependent environment | Improved application portability |

#### Skills Demonstrated

- NoSQL database development
- MongoDB query construction
- Python and PyMongo integration
- CRUD operations
- Database filtering and sorting
- Database pagination
- Field projection
- Dynamic data retrieval
- Input validation
- Modular software design
- Database-driven user interface development

#### Benefits of the Enhancement

- Greater flexibility when searching database records
- Improved database query reusability
- More precise search results
- Improved application portability
- Improved code maintainability
- Reduced retrieval of unnecessary document fields
- Better foundation for future application expansion

[View Enhanced Source Code](https://github.com/Carl32623/Carl32623.github.io/tree/master/artifacts/databases/enhanced){: .btn .btn--primary}

### Database Design and Functionality

*Database design and functionality coming soon.*

### Application Screenshots

*Application screenshots coming soon.*

### Artifact Narrative

*Artifact narrative coming soon.*

### Source Code

Both versions of the Animal Rescue Dashboard are available
for review through my GitHub repository.

| Artifact | Description | Source Code |
|---|---|---|
| Original | Original CS 340 Animal Rescue Dashboard | [View Source Code](https://github.com/Carl32623/Carl32623.github.io/tree/master/artifacts/databases/original) |
| Enhanced | CS 499 dashboard with enhanced database functionality | [View Source Code](https://github.com/Carl32623/Carl32623.github.io/tree/master/artifacts/databases/enhanced) |