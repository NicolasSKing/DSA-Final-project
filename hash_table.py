class HashTable:
    """Hash table with separate chaining."""

    def __init__(self, capacity=64):
        self.capacity = capacity
        self.size = 0
        self.buckets = [[] for _ in range(capacity)]

    def _hash(self, key):
        h = 0
        for ch in key:
            h = (h * 31 + ord(ch)) % self.capacity
        return h

    