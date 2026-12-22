from hash_table import HashTable
from sorting import merge_sort


class TrieNode:
    def __init__(self):
        self.children = HashTable(4)  # letter -> TrieNode
        self.count = 0                # above 0 means a word ends here


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word, count):
        node = self.root
        for ch in word:
            child = node.children.get(ch)
            if child is None:
                child = TrieNode()
                node.children.put(ch, child)
            node = child
        node.count = count

