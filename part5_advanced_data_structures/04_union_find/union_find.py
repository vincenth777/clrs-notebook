"""Union-find / disjoint set (CLRS Ch. 19 / 21)."""


class DisjointSet:
    def __init__(self):
        raise NotImplementedError("Implement DisjointSet")

    def make_set(self, x):
        raise NotImplementedError

    def find(self, x):
        raise NotImplementedError

    def union(self, x, y):
        raise NotImplementedError

    def connected(self, x, y):
        raise NotImplementedError

    def count(self):
        raise NotImplementedError
