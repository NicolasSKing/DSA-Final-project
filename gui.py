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

class SearchApp:
    def __init__(self, root):
        self.idx = SearchIndex(DOCS)
        self.vocabulary = HashTable()
        self.trie = Trie()
        for word, postings in self.idx.index.items():
            total = 0
            for name, count in postings.items():
                total += count
            self.vocabulary.put(word, total)
            self.trie.insert(word, total)
        self.results = []
        self.suggestion = ""

        root.title("DSA Search Engine")
        root.geometry("800x680")
        root.configure(bg=BG)

        tk.Label(root, text="DSA Search Engine", bg=BG, fg=DARK,
                 font=("Georgia", 26, "bold")).pack(pady=(20, 10))
