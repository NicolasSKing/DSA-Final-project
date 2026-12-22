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


    def suggest(self, prefix, limit=5):
        """Words starting with prefix, most frequent first."""
        node = self.root
        for ch in prefix.lower():
            node = node.children.get(ch)
            if node is None:
                return []
        found = []
        self._collect(node, prefix.lower(), found)
        found = merge_sort(found, key=lambda f: (-f[1], f[0]))
        return [word for word, count in found[:limit]]

    def _collect(self, node, word, found):
        if node.count > 0:
            found.append((word, node.count))
        for ch, child in node.children.items():
            self._collect(child, word + ch, found)
