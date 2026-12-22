import os
import tkinter as tk

from autocorrect import correct
from hash_table import HashTable
from indexer import SearchIndex, tokenize
from trie import Trie

# folder of this file, so the app runs from anywhere
BASE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(BASE, "dataset", "docs")

# colors
BG = "#e8ecfa"
DARK = "#13111f"
ACCENT = "#5b4fe9"