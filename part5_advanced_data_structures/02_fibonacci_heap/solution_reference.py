"""Reference solution: Fibonacci heap (CLRS Ch. 19)."""


class _Node:
    __slots__ = ("key", "degree", "mark", "parent", "child", "left", "right")

    def __init__(self, key):
        self.key = key
        self.degree = 0
        self.mark = False
        self.parent = None
        self.child = None
        self.left = self
        self.right = self


class FibonacciHeap:
    def __init__(self):
        self.min = None
        self._size = 0

    def is_empty(self):
        return self.min is None

    def __len__(self):
        return self._size

    @staticmethod
    def _insert_into_list(root, node):
        """Splice node (a single node) into the circular list containing root."""
        if root is None:
            return node
        node.left = root
        node.right = root.right
        root.right.left = node
        root.right = node
        return root

    def insert(self, key):
        node = _Node(key)
        self.min = self._insert_into_list(self.min, node)
        if key < self.min.key:
            self.min = node
        self._size += 1
        return node

    def minimum(self):
        if self.min is None:
            raise IndexError("heap is empty")
        return self.min.key

    @staticmethod
    def _remove_from_list(node):
        node.left.right = node.right
        node.right.left = node.left

    def _iter_list(self, start):
        if start is None:
            return
        node = start
        while True:
            yield node
            node = node.right
            if node is start:
                break

    def extract_min(self):
        z = self.min
        if z is None:
            raise IndexError("heap is empty")
        if z.child is not None:
            children = list(self._iter_list(z.child))
            for c in children:
                c.parent = None
            # merge children into root list
            for c in children:
                c.left = c
                c.right = c
                self.min = self._insert_into_list(self.min, c)
        self._remove_from_list(z)
        if z is z.right:
            self.min = None
        else:
            self.min = z.right
            self._consolidate()
        self._size -= 1
        return z.key

    def _consolidate(self):
        A = []

        def place(slot, node):
            while slot >= len(A):
                A.append(None)
            A[slot] = node

        roots = list(self._iter_list(self.min))
        for w in roots:
            if w.parent is not None:
                continue  # was linked away as a child during this pass
            x = w
            d = x.degree
            while d < len(A) and A[d] is not None:
                y = A[d]
                if x.key > y.key:
                    x, y = y, x
                self._link(y, x)
                A[d] = None
                d += 1
            place(d, x)

        nodes = [node for node in A if node is not None]
        self.min = None
        for node in nodes:
            node.left = node
            node.right = node
            node.parent = None
        if nodes:
            for i, node in enumerate(nodes):
                node.left = nodes[i - 1]
                node.right = nodes[(i + 1) % len(nodes)]
            self.min = min(nodes, key=lambda nd: nd.key)

    def _link(self, y, x):
        """Make y a child of x (y, x are roots; x.key <= y.key)."""
        self._remove_from_list(y)
        y.left = y
        y.right = y
        y.parent = x
        x.child = self._insert_into_list(x.child, y)
        x.degree += 1
        y.mark = False

    def decrease_key(self, node, new_key):
        if new_key > node.key:
            raise ValueError("new key is greater than current key")
        node.key = new_key
        y = node.parent
        if y is not None and node.key < y.key:
            self._cut(node, y)
            self._cascading_cut(y)
        if node.key < self.min.key:
            self.min = node

    def _cut(self, x, y):
        self._remove_from_list(x)
        y.degree -= 1
        if y.child is x:
            y.child = x.right if x.right is not x else None
        x.left = x
        x.right = x
        x.parent = None
        x.mark = False
        self.min = self._insert_into_list(self.min, x)

    def _cascading_cut(self, y):
        z = y.parent
        if z is not None:
            if not y.mark:
                y.mark = True
            else:
                self._cut(y, z)
                self._cascading_cut(z)
