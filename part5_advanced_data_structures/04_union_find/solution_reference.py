"""Reference solution: union-find with rank + path compression."""


class DisjointSet:
    def __init__(self):
        self.parent = {}
        self.rank = {}
        self._count = 0

    def make_set(self, x):
        if x not in self.parent:
            self.parent[x] = x
            self.rank[x] = 0
            self._count += 1

    def find(self, x):
        if x not in self.parent:
            self.make_set(x)
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        self._count -= 1

    def connected(self, x, y):
        return self.find(x) == self.find(y)

    def count(self):
        return self._count
