#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Jul 26 13:13:28 2025
Updated on Sat Aug 02 16:58:22 2025

@author: carllalonde_snhu
"""

from pymongo import MongoClient
from bson.objectid import ObjectId
from pprint import pprint


class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    # Enhanced
    # Removed hardcoded Apporto connection information 
    # Allows application to connect to local MongoDB server.
    def __init__(self):
        # Initialize the local MongoDB connection
        self.client = MongoClient(
            "mongodb://localhost:27017/",
            serverSelectionTimeoutMS=5000
        )

        # Select the database and collection
        self.database = self.client["AAC"]
        self.collection = self.database["animals"]

    # Insert a document into the MongoDB collection
    def create(self, data):
        if data is not None and isinstance(data, dict):
            try:
                insert_result = self.collection.insert_one(data)
                if insert_result.acknowledged:
                    print(f"Document inserted with _id: {insert_result.inserted_id}")
                    return True
                else:
                    print("Insert was not acknowledged by MongoDB.")
                    return False
            except Exception as e:
                print(f"Error inserting data: {e}")
                return False
        else:
            print("Invalid data.")
            return False

    # Find and Read a document
    # Enhancement: Supports sorting, pagination, and field projection.
    def read(self, query, sort=None, limit=0, skip=0, projection=None):
        if query is not None and isinstance(query, dict):
            try:
                # Retrieve documents matching the query.
                cursor = self.collection.find(query, projection)

                # Apply database level sorting.
                if sort:
                    cursor = cursor.sort(sort)

                # Skip records for pagination
                if skip > 0:
                    cursor = cursor.skip(skip)

                # Limit the number of returned records.
                if limit > 0:
                    cursor = cursor.limit(limit)

                # Return the matching records.
                return list(cursor)

            except Exception as e:
                print(f"Error reading data: {e}")
                return[]

            else:
                print("Invalid query.")
                return[]
        

    # Update a document
    def update(self, query, updatedValues):
        if query is not None and updatedValues is not None:
            if isinstance(query, dict) and isinstance(updatedValues, dict):
                try:
                    results = self.collection.update_many(query, {'$set': updatedValues})
                    print(f"Found {results.matched_count} document(s).")
                    print(f"Updated {results.modified_count} document(s).")
                    return results.modified_count
                except Exception as e:
                    print(f"An error occurred during update: {e}")
                    return 0
            else:
                print("Both query and updatedValues must be dictionaries.")
                return 0
        else:
            print("Query and updated values cannot be empty.")
            return 0

    # Delete a document from the collection
    def delete(self, query):
        if query is not None:
            if isinstance(query, dict):
                try:
                    results = self.collection.delete_many(query)
                    print(f"Deleted {results.deleted_count} document(s).")
                    return results.deleted_count
                except Exception as e:
                    print(f"An error occurred during delete: {e}")
                    return 0
            else:
                print("Query must be a dictionary.")
                return 0
        else:
            print("Query cannot be empty.")
            return 0

    # Build dynamic query based on selected search information.
    def build_query(self, animal_type=None, breed=None, min_age=None, max_age=None, sex=None, outcome_type=None):
        query = {}

        # Filter by animal type.
        if animal_type:
            query["animal_type"] = animal_type

        # Filter by breed
        if breed:
            query["breed"] = breed

        # Filter by min and max age in weeks.
        if min_age is not None or max_age is not None:
            age_filter = {}

            if min_age is not None:
                age_filter["$gte"] = min_age

            if max_age is not None:
                age_filter["$lte"] = max_age

            query["age_upon_outcome_in_weeks"] = age_filter

        # Filter by sex.
        if sex:
            query["sex_upon_outcome"] = sex

        # Filter by outcome type.
        if outcome_type:
            query["outcome_type"] = outcome_type

        # Return the constructed MongoDB query.
        return query

    # Retrieve unique values from a specified database field.
    def get_distinct(self, field, query=None):
        try:
            if query is None:
                query = {}

            # Retireve unique values from MongoDB
            values = self.collection.distinct(field, query)

            # Remove empty values and sort the results.
            return sorted(
                value for value in values
                if isinstance(value, str) and value.strip()
            )

        except Exception as e:
            print(f"Error retrieving distinc values: {e}")
            return []