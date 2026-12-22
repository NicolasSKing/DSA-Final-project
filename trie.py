from hash_table import HashTable
from sorting import merge_sort


class TrieNode:
    def __init__(self):
        self.children = HashTable(4)  # letter -> TrieNode
        self.count = 0                # above 0 means a word ends here


class Trie:
    def __init__(self):
        self.root = TrieNode()