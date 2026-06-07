"""Reference solution: doubly linked list."""


class _Node:
    __slots__ = ("key", "prev", "next")

    def __init__(self, key):
        self.key = key
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def insert_front(self, key):
        node = _Node(key)
        node.next = self.head
        if self.head is not None:
            self.head.prev = node
        else:
            self.tail = node
        self.head = node
        self._size += 1

    def append(self, key):
        node = _Node(key)
        node.prev = self.tail
        if self.tail is not None:
            self.tail.next = node
        else:
            self.head = node
        self.tail = node
        self._size += 1

    def _find(self, key):
        cur = self.head
        while cur is not None:
            if cur.key == key:
                return cur
            cur = cur.next
        return None

    def search(self, key):
        return self._find(key) is not None

    def delete(self, key):
        node = self._find(key)
        if node is None:
            return False
        if node.prev is not None:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next is not None:
            node.next.prev = node.prev
        else:
            self.tail = node.prev
        self._size -= 1
        return True

    def to_list(self):
        out = []
        cur = self.head
        while cur is not None:
            out.append(cur.key)
            cur = cur.next
        return out

    def __len__(self):
        return self._size
