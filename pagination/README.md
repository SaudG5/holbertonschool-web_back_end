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
| `1-simple_pagination.py` | `Server.get_page(page, page_size)` returns the rows of the requested page |
| `2-hypermedia_pagination.py` | `Server.get_hyper(page, page_size)` returns the page with its hypermedia metadata |
| `3-hypermedia_del_pagination.py` | `Server.get_hyper_index(index, page_size)` returns a page that stays correct when rows are deleted |
