"""Order-statistic tree (CLRS Ch. 14)."""


class OSTree:
    def __init__(self):
        raise NotImplementedError("Implement OSTree")

    def insert(self, key):
        raise NotImplementedError

    def delete(self, key):
        raise NotImplementedError

    def select(self, i):
        raise NotImplementedError

    def rank(self, key):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError
