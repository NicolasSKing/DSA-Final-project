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

    def draw_bar(self, event):
        width = event.width
        self.bar.delete("shape")
        # pill = two circles joined by a rectangle
        for x in (0, width - 64):
            self.bar.create_oval(x, 0, x + 63, 63, fill=DARK, outline=DARK, tags="shape")
        self.bar.create_rectangle(32, 0, width - 32, 64, fill=DARK, outline=DARK,
                                  tags="shape")
        # magnifying glass (click to search)
        self.bar.create_oval(24, 20, 42, 38, outline="white", width=3,
                             tags=("shape", "find"))
        self.bar.create_line(40, 36, 49, 45, fill="white", width=3,
                             tags=("shape", "find"))
        # X button (click to clear)
        self.bar.create_text(width - 36, 31, text="\u2715", fill="white",
                             font=("Segoe UI", 14), tags=("shape", "clear"))
        self.bar.tag_bind("find", "<Button-1>", lambda e: self.search())
        self.bar.tag_bind("clear", "<Button-1>", lambda e: self.clear())
        self.bar.itemconfig(self.entry_window, width=max(width - 140, 50))

    def clear(self):
        self.entry.delete(0, "end")
        self.dropdown.pack_forget()
        self.did_you_mean.config(text="")
        self.results = []
        self.result_list.delete(0, "end")
        self.show_text("")
        self.entry.focus()

    def on_type(self, event):
        if event.keysym in ("Return", "Down", "Up"):
            return
        text = self.entry.get()
        words = tokenize(text)
        # suggest only while the last word is still being typed
        if not words or not text[-1].isalnum():
            self.dropdown.pack_forget()
            return
        suggestions = self.trie.suggest(words[-1])
        self.dropdown.delete(0, "end")
        for word in suggestions:
            self.dropdown.insert("end", word)
        if suggestions:
            self.dropdown.pack(fill="x", padx=70, before=self.did_you_mean)
        else:
            self.dropdown.pack_forget()

    def enter_dropdown(self, event):
        if self.dropdown.winfo_ismapped():
            self.dropdown.focus()
            self.dropdown.selection_set(0)
            self.dropdown.activate(0)

    def pick_suggestion(self, event):
        selected = self.dropdown.curselection()
        if not selected:
            return
        words = tokenize(self.entry.get())
        words[-1] = self.dropdown.get(selected[0])
        self.set_query(" ".join(words))

    def set_query(self, text):
        self.entry.delete(0, "end")
        self.entry.insert(0, text)
        self.entry.focus()
        self.search()

    def search(self):
        self.dropdown.pack_forget()
        query = self.entry.get()

        words = tokenize(query)
        fixed = []
        for word in words:
            limit = 1 if len(word) <= 3 else 2
            fixed.append(correct(word, self.vocabulary, limit) or word)
        self.suggestion = " ".join(fixed) if fixed != words else ""
        self.did_you_mean.config(
            text=f"Did you mean: {self.suggestion}?" if self.suggestion else "")

        self.results = self.idx.search(query)
        self.result_list.delete(0, "end")
        for rank, (name, score) in enumerate(self.results, 1):
            self.result_list.insert("end", f"  {rank:>2}.  {name}    (score {score:.4f})")
        if not self.results:
            self.result_list.insert("end", "No results found.")
        self.show_text("Click a result to read the document.")

        def use_correction(self, event):
            if self.suggestion:
                self.set_query(self.suggestion)

        def show_document(self, event):
            selected = self.result_list.curselection()
            if not selected or not self.results:
                return
            name = self.results[selected[0]][0]
            with open(os.path.join(DOCS, name), encoding="utf-8") as f:
                self.show_text(f.read())

        def show_text(self, text):
            self.preview.config(state="normal")
            self.preview.delete("1.0", "end")
            self.preview.insert("1.0", text)
            self.preview.config(state="disabled")

    if __name__ == "__main__":
        root = tk.Tk()
        SearchApp(root)
        root.mainloop()