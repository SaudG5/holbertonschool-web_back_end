# Pagination

This project covers how to paginate a dataset in Python:

* with simple `page` and `page_size` parameters
* with hypermedia metadata (HATEOAS)
* in a deletion-resilient manner

## Requirements

* Ubuntu 20.04 LTS, Python 3.9
* `pycodestyle` 2.5
* Dataset: `Popular_Baby_Names.csv`

## Files

| File | Description |
| --- | --- |
| `0-simple_helper_function.py` | `index_range(page, page_size)` returns the start and end indexes for a page |