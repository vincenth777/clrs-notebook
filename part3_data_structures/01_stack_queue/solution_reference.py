"""Reference solution: Stack and Queue."""


class Stack:
    def __init__(self):
        self._data = []

    def push(self, x):
        self._data.append(x)

    def pop(self):
        if not self._data:
            raise IndexError("pop from empty stack")
        return self._data.pop()

    def peek(self):
        if not self._data:
            raise IndexError("peek from empty stack")
        return self._data[-1]

    def is_empty(self):
        return not self._data

    def __len__(self):
        return len(self._data)


class Queue:
    def __init__(self):
        self._data = []
        self._head = 0

    def enqueue(self, x):
        self._data.append(x)

    def dequeue(self):
        if self._head >= len(self._data):
            raise IndexError("dequeue from empty queue")
        x = self._data[self._head]
        self._data[self._head] = None
        self._head += 1
        if self._head > 64 and self._head * 2 >= len(self._data):
            self._data = self._data[self._head :]
            self._head = 0
        return x

    def is_empty(self):
        return self._head >= len(self._data)

    def __len__(self):
        return len(self._data) - self._head
