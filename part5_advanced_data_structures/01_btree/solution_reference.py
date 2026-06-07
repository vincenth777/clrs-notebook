"""Reference solution: B-tree insert/search/traverse (CLRS Ch. 18)."""


class _Node:
    __slots__ = ("keys", "children", "leaf")

    def __init__(self, leaf):
        self.keys = []
        self.children = []
        self.leaf = leaf


class BTree:
    def __init__(self, t):
        if t < 2:
            raise ValueError("minimum degree t must be >= 2")
        self.t = t
        self.root = _Node(leaf=True)

    def search(self, key, node=None):
        node = self.root if node is None else node
        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1
        if i < len(node.keys) and node.keys[i] == key:
            return True
        if node.leaf:
            return False
        return self.search(key, node.children[i])

    def _split_child(self, parent, i):
        t = self.t
        full = parent.children[i]
        new = _Node(leaf=full.leaf)
        mid_key = full.keys[t - 1]

        new.keys = full.keys[t:]
        full.keys = full.keys[: t - 1]
        if not full.leaf:
            new.children = full.children[t:]
            full.children = full.children[:t]

        parent.children.insert(i + 1, new)
        parent.keys.insert(i, mid_key)

    def _insert_nonfull(self, node, key):
        t = self.t
        if node.leaf:
            i = len(node.keys) - 1
            node.keys.append(None)
            while i >= 0 and key < node.keys[i]:
                node.keys[i + 1] = node.keys[i]
                i -= 1
            node.keys[i + 1] = key
        else:
            i = len(node.keys) - 1
            while i >= 0 and key < node.keys[i]:
                i -= 1
            i += 1
            if len(node.children[i].keys) == 2 * t - 1:
                self._split_child(node, i)
                if key > node.keys[i]:
                    i += 1
            self._insert_nonfull(node.children[i], key)

    def insert(self, key):
        t = self.t
        root = self.root
        if len(root.keys) == 2 * t - 1:
            new_root = _Node(leaf=False)
            new_root.children.append(root)
            self.root = new_root
            self._split_child(new_root, 0)
            self._insert_nonfull(new_root, key)
        else:
            self._insert_nonfull(root, key)

    def traverse(self):
        out = []

        def walk(node):
            for i, key in enumerate(node.keys):
                if not node.leaf:
                    walk(node.children[i])
                out.append(key)
            if not node.leaf:
                walk(node.children[len(node.keys)])

        walk(self.root)
        return out
