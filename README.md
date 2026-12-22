# DSA Final Project: Search Engine

A search engine with autocomplete, autocorrect and ranked results, written in Python.

## Requirements
- Python 3 (includes Tkinter on Windows). No other libraries needed.

## How to run
1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run `python gui.py`

## Tests
- `python test_search.py` checks search and ranking.
- `python test_words.py` checks autocomplete and autocorrect.

## Files
| File | Purpose |
|---|---|
| `gui.py` | Graphical interface |
| `indexer.py` | Inverted index and TF-IDF ranking |
| `hash_table.py` | Hash table |
| `sorting.py` | Merge sort |
| `trie.py` | Autocomplete |
| `autocorrect.py` | Edit distance |
| `dataset/` | Shared documents and test cases |
