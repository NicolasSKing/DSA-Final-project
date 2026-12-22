import sys
from indexer import SearchIndex

idx = SearchIndex("dataset/docs")
print("documents:", idx.total_docs, "| unique words:", idx.index.size)
for q in ["dijkstra", "binary search", "cache memory", "inverted index", "microcontroller"]:
    print("\n" + q)
    for name, score in idx.search(q, 5):
        print(f"  {score:.4f}  {name}")