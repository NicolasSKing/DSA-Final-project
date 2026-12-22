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
        # rounded search bar drawn on a canvas
        self.bar = tk.Canvas(root, height=64, bg=BG, highlightthickness=0)
        self.bar.pack(fill="x", padx=40)
        self.entry = tk.Entry(self.bar, font=("Segoe UI", 15), bg=DARK, fg="white",
                              insertbackground="white", relief="flat",
                              highlightthickness=0)
        self.entry_window = self.bar.create_window(70, 32, window=self.entry, anchor="w")
        self.bar.bind("<Configure>", self.draw_bar)

        self.dropdown = tk.Listbox(root, font=("Segoe UI", 12), height=5, bg=DARK,
                                   fg="white", selectbackground=ACCENT,
                                   relief="flat", highlightthickness=0,
                                   activestyle="none")

        self.did_you_mean = tk.Label(root, bg=BG, fg=ACCENT, cursor="hand2",
                                     font=("Segoe UI", 12, "underline"))
        self.did_you_mean.pack(anchor="w", padx=60, pady=6)

        self.result_list = tk.Listbox(root, font=("Segoe UI", 11), height=10, bg="white",
                                      fg=DARK, selectbackground=ACCENT,
                                      selectforeground="white", relief="flat",
                                      highlightthickness=0, activestyle="none")
        self.result_list.pack(fill="x", padx=40)

        self.preview = tk.Text(root, wrap="word", font=("Segoe UI", 11), bg="white",
                               fg=DARK, relief="flat", highlightthickness=0,
                               padx=14, pady=12, state="disabled")
        self.preview.pack(fill="both", expand=True, padx=40, pady=(12, 20))

        self.entry.bind("<KeyRelease>", self.on_type)
        self.entry.bind("<Return>", lambda e: self.search())
        self.entry.bind("<Down>", self.enter_dropdown)
        self.dropdown.bind("<ButtonRelease-1>", self.pick_suggestion)
        self.dropdown.bind("<Return>", self.pick_suggestion)
        self.did_you_mean.bind("<Button-1>", self.use_correction)
        self.result_list.bind("<<ListboxSelect>>", self.show_document)
        self.entry.focus()
