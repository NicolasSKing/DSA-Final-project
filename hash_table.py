class HashTable:
    """Hash table with separate chaining."""

    def __init__(self, capacity=64):
        self.capacity = capacity
        self.size = 0
        self.buckets = [[] for _ in range(capacity)]