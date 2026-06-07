"""Stack and Queue (CLRS Ch. 10)."""


class Stack:
    def __init__(self):
        raise NotImplementedError("Implement Stack")

    def push(self, x):
        raise NotImplementedError

    def pop(self):
        raise NotImplementedError

    def peek(self):
        raise NotImplementedError

    def is_empty(self):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError


class Queue:
    def __init__(self):
        raise NotImplementedError("Implement Queue")

    def enqueue(self, x):
        raise NotImplementedError

    def dequeue(self):
        raise NotImplementedError

    def is_empty(self):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError
