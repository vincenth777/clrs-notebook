"""Reference solution: size-augmented order-statistic tree."""


class _Node:
    __slots__ = ("key", "left", "right", "size")

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.size = 1


def _size(node):
    return node.size if node is not None else 0


class OSTree:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return _Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        else:
            node.right = self._insert(node.right, key)
        node.size = 1 + _size(node.left) + _size(node.right)
        return node

    def delete(self, key):
        self.root, found = self._delete(self.root, key)
        return found

    def _delete(self, node, key):
        if node is None:
            return None, False
        if key < node.key:
            node.left, found = self._delete(node.left, key)
        elif key > node.key:
            node.right, found = self._delete(node.right, key)
        else:
            found = True
            if node.left is None:
                return node.right, True
            if node.right is None:
                return node.left, True
            succ = node.right
            while succ.left is not None:
                succ = succ.left
            node.key = succ.key
            node.right, _ = self._delete(node.right, succ.key)
        node.size = 1 + _size(node.left) + _size(node.right)
        return node, found

    def select(self, i):
        if not 1 <= i <= _size(self.root):
            raise IndexError("i out of range")
        node = self.root
        while node is not None:
            r = _size(node.left) + 1
            if i == r:
                return node.key
            elif i < r:
                node = node.left
            else:
                i -= r
                node = node.right
        raise IndexError("i out of range")

    def rank(self, key):
        count = 0
        node = self.root
        while node is not None:
            if key <= node.key:
                node = node.left
            else:
                count += _size(node.left) + 1
                node = node.right
        return count

    def __len__(self):
        return _size(self.root)
