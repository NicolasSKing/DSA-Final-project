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

    def _add(self, name, words):
        self.total_docs += 1
        self.lengths.put(name, len(words))
        for word in words:
            postings = self.index.get(word)
            if postings is None:
                postings = HashTable(capacity=8)
                self.index.put(word, postings)
            postings.put(name, postings.get(name, 0) + 1)

    def search(self, query, limit=10):
        """Return (filename, score) pairs, best first."""
        scores = HashTable()   # filename -> TF-IDF total
        matched = HashTable()  # filename -> number of query words found
        terms = tokenize(query)
        for term in terms:
            postings = self.index.get(term)
            if postings is None:
                continue
            idf = math.log(self.total_docs / postings.size) + 1
            for name, count in postings.items():
                tf = count / self.lengths.get(name)
                score = tf * idf
                if term in tokenize(name):  # bonus: word is in the title
                    score += 0.1 * idf
                scores.put(name, scores.get(name, 0) + score)
                matched.put(name, matched.get(name, 0) + 1)
        results = list(scores.items())
        # more query words matched first, then higher score, then filename
        results = merge_sort(results, key=lambda r: (-matched.get(r[0]), -r[1], r[0]))
        return results[:limit]