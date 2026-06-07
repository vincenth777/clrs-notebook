"""Reference solution: binary search tree."""


class _Node:
    __slots__ = ("key", "left", "right", "parent")

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.parent = None


class BST:
    def __init__(self):
        self.root = None
        self._size = 0

    def insert(self, key):
        z = _Node(key)
        y = None
        x = self.root
        while x is not None:
            y = x
            x = x.left if key < x.key else x.right
        z.parent = y
        if y is None:
            self.root = z
        elif key < y.key:
            y.left = z
        else:
            y.right = z
        self._size += 1

    def _find(self, key):
        x = self.root
        while x is not None and x.key != key:
            x = x.left if key < x.key else x.right
        return x

    def search(self, key):
        return self._find(key) is not None

    def _min_node(self, x):
        while x.left is not None:
            x = x.left
        return x

    def _max_node(self, x):
        while x.right is not None:
            x = x.right
        return x

    def minimum(self):
        if self.root is None:
            raise IndexError("empty tree")
        return self._min_node(self.root).key

    def maximum(self):
        if self.root is None:
            raise IndexError("empty tree")
        return self._max_node(self.root).key

    def _transplant(self, u, v):
        if u.parent is None:
            self.root = v
        elif u is u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v
        if v is not None:
            v.parent = u.parent

    def delete(self, key):
        z = self._find(key)
        if z is None:
            return False
        if z.left is None:
            self._transplant(z, z.right)
        elif z.right is None:
            self._transplant(z, z.left)
        else:
            y = self._min_node(z.right)
            if y.parent is not z:
                self._transplant(y, y.right)
                y.right = z.right
                y.right.parent = y
            self._transplant(z, y)
            y.left = z.left
            y.left.parent = y
        self._size -= 1
        return True

    def inorder(self):
        out = []
        stack = []
        x = self.root
        while stack or x is not None:
            while x is not None:
                stack.append(x)
                x = x.left
            x = stack.pop()
            out.append(x.key)
            x = x.right
        return out

    def __len__(self):
        return self._size
