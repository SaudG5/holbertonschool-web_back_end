#!/usr/bin/env python3
"""
Module that provides a Server class with deletion-resilient
hypermedia pagination of a dataset of baby names.
"""
import csv
from typing import Any, Dict, List, Optional


class Server:
    """Server class to paginate a database of popular baby names.
    """
    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the server with empty dataset caches.
        """
        self.__dataset = None
        self.__indexed_dataset = None

    def dataset(self) -> List[List]:
        """Load the dataset from the CSV file once and return the cached rows.
        """
        if self.__dataset is None:
            with open(self.DATA_FILE) as f:
                reader = csv.reader(f)
                dataset = [row for row in reader]
            self.__dataset = dataset[1:]

        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List]:
        """Return the dataset indexed by sorting position, starting at 0.
        """
        if self.__indexed_dataset is None:
            dataset = self.dataset()
            self.__indexed_dataset = {
                i: dataset[i] for i in range(len(dataset))
            }
        return self.__indexed_dataset

    def get_hyper_index(self, index: Optional[int] = None,
                        page_size: int = 10) -> Dict[str, Any]:
        """
        Return a page of the dataset starting at the given index, skipping
        deleted rows, along with the next index to query.
        """
        if index is None:
            index = 0
        total = len(self.dataset())
        assert isinstance(index, int) and 0 <= index < total
        assert isinstance(page_size, int) and page_size > 0

        indexed = self.indexed_dataset()
        data = []
        next_index = None
        for i in range(index, total):
            if i not in indexed:
                continue
            if len(data) == page_size:
                next_index = i
                break
            data.append(indexed[i])

        return {
            'index': index,
            'data': data,
            'page_size': len(data),
            'next_index': next_index
        }
