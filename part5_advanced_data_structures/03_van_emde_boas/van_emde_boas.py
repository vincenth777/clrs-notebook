"""van Emde Boas tree (CLRS Ch. 20)."""


class VanEmdeBoasTree:
    def __init__(self, u):
        raise NotImplementedError("Implement VanEmdeBoasTree")

    def insert(self, x):
        raise NotImplementedError

    def delete(self, x):
        raise NotImplementedError

    def member(self, x):
        raise NotImplementedError

    def minimum(self):
        raise NotImplementedError

    def maximum(self):
        raise NotImplementedError

    def successor(self, x):
        raise NotImplementedError

    def predecessor(self, x):
        raise NotImplementedError
