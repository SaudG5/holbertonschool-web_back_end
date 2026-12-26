#!/usr/bin/env python3
"""
Module that provides a helper function to calculate pagination indexes.
"""
from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """
    Return the start index and end index of the items to display
    for the given 1-indexed page number and page size.
    """
    start = (page - 1) * page_size
    end = start + page_size
    return (start, end)
