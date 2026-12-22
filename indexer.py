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