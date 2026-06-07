"""Fibonacci heap (CLRS Ch. 19)."""


class FibonacciHeap:
    def __init__(self):
        raise NotImplementedError("Implement FibonacciHeap")

    def insert(self, key):
        raise NotImplementedError

    def minimum(self):
        raise NotImplementedError

    def extract_min(self):
        raise NotImplementedError

    def decrease_key(self, node, new_key):
        raise NotImplementedError

    def is_empty(self):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError
