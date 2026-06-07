"""Reference solution: van Emde Boas tree (CLRS Ch. 20)."""


class _VEB:
    def __init__(self, u):
        self.u = u
        self.min = None
        self.max = None
        if u > 2:
            k = u.bit_length() - 1
            self.lower_sqrt = 1 << (k // 2)
            self.upper_sqrt = 1 << ((k + 1) // 2)
            self.summary = None
            self.cluster = {}
        else:
            self.lower_sqrt = 1
            self.upper_sqrt = 1

    def high(self, x):
        return x // self.lower_sqrt

    def low(self, x):
        return x % self.lower_sqrt

    def index(self, h, l):
        return h * self.lower_sqrt + l

    def _get_cluster(self, h, create=False):
        c = self.cluster.get(h)
        if c is None and create:
            c = _VEB(self.lower_sqrt)
            self.cluster[h] = c
        return c

    def _get_summary(self, create=False):
        if self.summary is None and create:
            self.summary = _VEB(self.upper_sqrt)
        return self.summary

    def member(self, x):
        if x == self.min or x == self.max:
            return True
        if self.u == 2:
            return False
        c = self._get_cluster(self.high(x))
        return c.member(self.low(x)) if c is not None else False

    def _empty_insert(self, x):
        self.min = x
        self.max = x

    def insert(self, x):
        if self.min is None:
            self._empty_insert(x)
            return
        if x < self.min:
            x, self.min = self.min, x
        if self.u > 2:
            h, l = self.high(x), self.low(x)
            c = self._get_cluster(h, create=True)
            if c.min is None:
                summary = self._get_summary(create=True)
                summary.insert(h)
                c._empty_insert(l)
            else:
                c.insert(l)
        if x > self.max:
            self.max = x

    def successor(self, x):
        if self.u == 2:
            if x == 0 and self.max == 1:
                return 1
            return None
        if self.min is not None and x < self.min:
            return self.min
        h, l = self.high(x), self.low(x)
        c = self._get_cluster(h)
        max_low = c.max if c is not None else None
        if max_low is not None and l < max_low:
            offset = c.successor(l)
            return self.index(h, offset)
        summary = self._get_summary()
        succ_cluster = summary.successor(h) if summary is not None else None
        if succ_cluster is None:
            return None
        offset = self._get_cluster(succ_cluster).min
        return self.index(succ_cluster, offset)

    def predecessor(self, x):
        if self.u == 2:
            if x == 1 and self.min == 0:
                return 0
            return None
        if self.max is not None and x > self.max:
            return self.max
        h, l = self.high(x), self.low(x)
        c = self._get_cluster(h)
        min_low = c.min if c is not None else None
        if min_low is not None and l > min_low:
            offset = c.predecessor(l)
            return self.index(h, offset)
        summary = self._get_summary()
        pred_cluster = summary.predecessor(h) if summary is not None else None
        if pred_cluster is None:
            if self.min is not None and x > self.min:
                return self.min
            return None
        offset = self._get_cluster(pred_cluster).max
        return self.index(pred_cluster, offset)

    def delete(self, x):
        if self.min == self.max:
            self.min = None
            self.max = None
            return
        if self.u == 2:
            self.min = 1 if x == 0 else 0
            self.max = self.min
            return
        if x == self.min:
            summary = self._get_summary()
            first_cluster = summary.min
            x = self.index(first_cluster, self._get_cluster(first_cluster).min)
            self.min = x
        h, l = self.high(x), self.low(x)
        c = self._get_cluster(h)
        c.delete(l)
        if c.min is None:
            self.cluster.pop(h, None)
            self.summary.delete(h)
            if x == self.max:
                summary_max = self.summary.max
                if summary_max is None:
                    self.max = self.min
                else:
                    self.max = self.index(
                        summary_max, self._get_cluster(summary_max).max
                    )
        elif x == self.max:
            self.max = self.index(h, c.max)


class VanEmdeBoasTree:
    def __init__(self, u):
        if u < 2 or (u & (u - 1)) != 0:
            raise ValueError("u must be a power of two >= 2")
        self.u = u
        self._root = _VEB(u)

    def _check(self, x):
        if not (0 <= x < self.u):
            raise ValueError("value out of universe range")

    def insert(self, x):
        self._check(x)
        if not self._root.member(x):
            self._root.insert(x)

    def delete(self, x):
        self._check(x)
        if self._root.member(x):
            self._root.delete(x)

    def member(self, x):
        if not (0 <= x < self.u):
            return False
        return self._root.member(x)

    def minimum(self):
        if self._root.min is None:
            raise IndexError("tree is empty")
        return self._root.min

    def maximum(self):
        if self._root.max is None:
            raise IndexError("tree is empty")
        return self._root.max

    def successor(self, x):
        self._check(x)
        return self._root.successor(x)

    def predecessor(self, x):
        self._check(x)
        return self._root.predecessor(x)
