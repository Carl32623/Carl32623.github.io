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

#### Database Architecture

The application utilizes MongoDB, a NoSQL document-oriented
database, to store and retrieve animal shelter records.

The application separates database operations from the
dashboard interface through a dedicated Python CRUD module.

| Component | Responsibility |
|---|---|
| MongoDB | Persistent document storage |
| PyMongo | Communication with MongoDB |
| AnimalShelter Class | Database operations and query construction |
| Pandas | Data processing |
| Plotly Dash | User interface and data visualization |

This separation of responsibilities improves modularity,
maintainability, and code reusability.

#### Database Structure

| Property | Value |
|---|---|
| Database Management System | MongoDB |
| Database Name | AAC |
| Collection Name | animals |
| Database Model | NoSQL document-oriented |
| Database Driver | PyMongo |
| Connection | Local MongoDB instance |

Each animal record is stored as a document within the
animals collection.

The following fields are utilized by the enhanced
search functionality:

| Field | Description |
|---|---|
| animal_type | Type of animal |
| breed | Animal breed |
| age_upon_outcome_in_weeks | Animal age in weeks |
| sex_upon_outcome | Sex of the animal |
| outcome_type | Recorded shelter outcome |

#### Dynamic Query Construction

The enhanced application constructs MongoDB queries
based on user-selected search criteria.

The following example demonstrates a query that
retrieves dogs between 26 and 156 weeks of age.

```python
query = {
    "animal_type": "Dog",
    "age_upon_outcome_in_weeks": {
        "$gte": 26,
        "$lte": 156
    }
}
```

The `$gte` and `$lte` operators allow the application
to retrieve records within a specified age range.

The query is constructed dynamically, allowing users
to combine multiple search criteria without requiring
a separate predefined query for every combination.

#### Database-Level Retrieval

The enhanced `read()` method supports sorting,
pagination, and field projection.

```python
cursor = self.collection.find(query, projection)

if sort:
    cursor = cursor.sort(sort)

if skip > 0:
    cursor = cursor.skip(skip)

if limit > 0:
    cursor = cursor.limit(limit)

return list(cursor)
```

| Operation | Purpose |
|---|---|
| find() | Retrieve matching documents |
| sort() | Control document ordering |
| skip() | Skip a specified number of records |
| limit() | Restrict the number of returned records |
| projection | Select which document fields are returned |

These operations provide greater control over database
retrieval and establish a foundation for future
scalability improvements.

#### Distinct Value Retrieval

MongoDB's `distinct()` operation is used to retrieve
unique values from a specified document field.

```python
values = self.collection.distinct(field, query)
```

This functionality allows the dashboard to dynamically
populate search dropdown menus using values stored
within the database.

#### Input Validation and Error Handling

The application incorporates validation and exception
handling to improve reliability.

- Validates dictionary-based database queries.
- Validates minimum and maximum age selections.
- Handles database operation exceptions.
- Removes empty values from dropdown options.
- Provides feedback through matching record counts.

These practices demonstrate the importance of reliable
database operations and appropriate handling of user
input.

#### Design Considerations

The enhanced database driver supports database-level
sorting and pagination, while the current dashboard
uses client-side table sorting and pagination.

Future improvements could include database indexing,
server-side pagination, configurable connection
settings, and authenticated database connections.

### Application Screenshots

#### Original Dashboard

<figure style="text-align: center;">
    <a href="{{ '/assets/images/databases/original-dashboard.png' | relative_url }}">
        <img src="{{ '/assets/images/databases/original-dashboard.png' | relative_url }}"
             alt="Original CS 340 Animal Rescue Dashboard"
             style="width: 100%; border: 1px solid #ccc;">
    </a>
    <figcaption>
        Figure 1. Original CS 340 Animal Rescue Dashboard
        reproduced locally with minor environment
        compatibility adjustments.
    </figcaption>
</figure>

#### Enhanced Dashboard

<figure style="text-align: center;">
    <a href="{{ '/assets/images/databases/enhanced-dashboard.png' | relative_url }}">
        <img src="{{ '/assets/images/databases/enhanced-dashboard.png' | relative_url }}"
             alt="Enhanced Animal Rescue Dashboard"
             style="width: 100%; border: 1px solid #ccc;">
    </a>
    <figcaption>
        Figure 2. Enhanced dashboard featuring advanced
        search functionality and 10,000 matching records
        before search criteria are applied.
    </figcaption>
</figure>

#### Advanced Database Search

<figure style="text-align: center;">
    <a href="{{ '/assets/images/databases/advanced-search.png' | relative_url }}">
        <img src="{{ '/assets/images/databases/advanced-search.png' | relative_url }}"
             alt="Advanced multi-criteria database search results"
             style="width: 100%; border: 1px solid #ccc;">
    </a>
    <figcaption>
        Figure 3. Advanced search combining animal type,
        breed, age range, and outcome type to narrow
        10,000 records to 124 matching results.
    </figcaption>
</figure>

#### Dynamic Dropdowns and Input Validation

<div style="display: flex; flex-wrap: wrap; gap: 20px; align-items: flex-start;">

    <figure style="flex: 1 1 250px; margin: 0; text-align: center;">
        <a href="{{ '/assets/images/databases/dynamic-dropdown.png' | relative_url }}">
            <img src="{{ '/assets/images/databases/dynamic-dropdown.png' | relative_url }}"
                 alt="Dynamic breed dropdown filtered by animal type"
                 style="width: 100%; max-width: 350px; border: 1px solid #ccc;">
        </a>
        <figcaption>
            Figure 4. Dynamic breed dropdown populated
            using distinct MongoDB values based on
            the selected animal type.
        </figcaption>
    </figure>

    <figure style="flex: 1 1 250px; margin: 0; text-align: center;">
        <a href="{{ '/assets/images/databases/input-validation.png' | relative_url }}">
            <img src="{{ '/assets/images/databases/input-validation.png' | relative_url }}"
                 alt="Invalid age range validation message"
                 style="width: 100%; max-width: 350px; border: 1px solid #ccc;">
        </a>
        <figcaption>
            Figure 5. Input validation preventing
            searches with an invalid age range.
        </figcaption>
    </figure>

</div>

#### MongoDB Database Integration

<figure style="text-align: center;">
    <a href="{{ '/assets/images/databases/mongodb-compass.png' | relative_url }}">
        <img src="{{ '/assets/images/databases/mongodb-compass.png' | relative_url }}"
             alt="Animal shelter documents displayed in MongoDB Compass"
             style="width: 100%; max-width: 800px; border: 1px solid #ccc;">
    </a>
    <figcaption>
        Figure 6. MongoDB Compass displaying animal
        shelter documents stored within the AAC
        database and animals collection.
    </figcaption>
</figure>

### Artifact Narrative

The artifact I selected for the databases category is the Animal Rescue Dashboard originally developed during July and August 2025 for CS 340: Client/Server Development. The application was designed for Grazioso Salvare, a fictional organization that identifies shelter animals suitable for search and rescue training. The application uses Python, MongoDB, PyMongo, and Plotly Dash to retrieve, filter, and visualize animal shelter records through an interactive dashboard.

I selected this artifact because it demonstrates my ability to develop database-driven applications and integrate database operations with a user interface. My enhancements included advanced search functionality, dynamic query construction, distinct value retrieval, field projection, and database-level sorting and pagination capabilities within the database driver. I also replaced the original Apporto database connection with a local MongoDB connection. These enhancements improved the application's flexibility, portability, and maintainability while preserving its original functionality.

This enhancement primarily addressed course outcomes three and four by applying database design principles, evaluating existing functionality, and utilizing appropriate tools and techniques to improve the application. It also partially addressed course outcome two through technical documentation and clear communication of database functionality. Removing hardcoded remote database credentials and implementing input validation supported aspects of course outcome five, although additional security measures, such as authenticated database connections, remain opportunities for future improvement.

Throughout the enhancement process, I gained a better understanding of MongoDB query operators, dynamic data retrieval, and the separation of database operations from application logic. One challenge involved transitioning the application from the university's Apporto environment to a local development environment. Testing helped me verify the enhanced functionality, including a multi-criteria search that narrowed 10,000 records to 124 matching results and validation that prevented invalid age ranges. This experience reinforced the importance of designing database applications that are flexible, reliable, and maintainable.

### Source Code

Both versions of the Animal Rescue Dashboard are available
for review through my GitHub repository.

| Artifact | Description | Source Code |
|---|---|---|
| Original | Original CS 340 Animal Rescue Dashboard | [View Source Code](https://github.com/Carl32623/Carl32623.github.io/tree/master/artifacts/databases/original) |
| Enhanced | CS 499 dashboard with enhanced database functionality | [View Source Code](https://github.com/Carl32623/Carl32623.github.io/tree/master/artifacts/databases/enhanced) |