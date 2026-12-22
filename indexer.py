import math
import os

from hash_table import HashTable
from sorting import merge_sort


def tokenize(text):
    """Lowercase the text and split it into words of letters and digits."""
    words, current = [], ""
    for ch in text.lower():
        if ch.isalnum():
            current += ch
        elif current:
            words.append(current)
            current = ""
    if current:
        words.append(current)
    return words

class SearchIndex:
    def __init__(self, folder):
        self.index = HashTable()    # word -> HashTable(filename -> count)
        self.lengths = HashTable()  # filename -> number of words
        self.total_docs = 0
        for name in os.listdir(folder):
            if name.endswith(".txt"):
                with open(os.path.join(folder, name), encoding="utf-8") as f:
                    self._add(name, tokenize(f.read()))