#!/usr/bin/env python3
"""
Module that provides a function to find schools by topic.
"""


def schools_by_topic(mongo_collection, topic):
    """
    Return the list of school documents in the given pymongo collection
    that have the given topic in their topics.
    """
    return list(mongo_collection.find({"topics": topic}))
