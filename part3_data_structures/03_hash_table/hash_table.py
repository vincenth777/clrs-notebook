"""Hash table with chaining (CLRS Ch. 11)."""


class HashTable:
    def __init__(self):
        raise NotImplementedError("Implement HashTable")

    def put(self, key, value):
        raise NotImplementedError

    def get(self, key):
        raise NotImplementedError

    def delete(self, key):
        raise NotImplementedError

    def contains(self, key):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError
