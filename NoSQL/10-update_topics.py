#!/usr/bin/env python3
"""
Module that provides a function to change the topics of a school document.
"""


def update_topics(mongo_collection, name, topics):
    """
    Replace the topics of every school document that has the given name
    with the given list of topics.
    """
    mongo_collection.update_many({"name": name}, {"$set": {"topics": topics}})
