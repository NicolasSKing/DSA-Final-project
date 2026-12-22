from autocorrect import correct
from hash_table import HashTable
from indexer import SearchIndex
from trie import Trie

idx = SearchIndex("dataset/docs")

# word -> total number of times it appears in all documents
vocabulary = HashTable()
trie = Trie()
for word, postings in idx.index.items():
    total = 0
    for name, count in postings.items():
        total += count
    vocabulary.put(word, total)
    trie.insert(word, total)

print("AUTOCOMPLETE")
for prefix in ["alg", "bin", "net", "mem"]:
    print(f"  {prefix}: {trie.suggest(prefix)}")

print("\nAUTOCORRECT")
for typo in ["algoritm", "dijksta", "binaary", "microcontroler",
             "databse", "compilor", "netwrok"]:
    print(f"  {typo} -> {correct(typo, vocabulary)}")