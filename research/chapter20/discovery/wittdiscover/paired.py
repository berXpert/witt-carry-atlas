"""Compile a discovered tree product into intersections of middle records."""
from dataclasses import dataclass

from .model import Chain


def _path(a, node):
    while node >= 0:
        yield node
        node = a.parent[node]


def _increments(a):
    return tuple(x if p < 0 else x-a.score[p] for p,x in zip(a.parent, a.score))


def product(a, b):
    """Index only if the path workload and the number of joint bins stay small."""
    def depths(tree):
        d = []
        for p in tree.parent:
            d.append(d[p]+1 if p >= 0 else 1)
        return d
    x, y = depths(a), depths(b)
    if sum(x[i]*y[j] for i,j in zip(a.cols,b.rows)) > 2_000_000:
        return Chain(a,b)
    # Count joint membership. No identification between independently learned
    # nodes is required, even if the two ordered middle axes differ.
    counts = {}
    cap = min(200000, a.shape[0]**2//3)
    for (left, right), mass in set_pairs(a.cols, b.rows).items():
        for u in _path(a, left):
            for v in _path(b, right):
                counts[u,v] = counts.get((u,v),0) + mass
        if len(counts) > cap:
            return Chain(a,b)
    da, db = _increments(a), _increments(b)
    terms = {(u,v): value * da[u] * db[v] for (u,v),value in counts.items()}
    return TreePair(a,b,terms)


def set_pairs(left, right):
    pairs = {}
    for p in zip(left, right):
        pairs[p] = pairs.get(p, 0) + 1
    return pairs


@dataclass(frozen=True)
class TreePair(Chain):
    terms: dict
    kind = "tree-product"

    @property
    def slots(self):
        return super().slots + 3*len(self.terms)

    @property
    def T(self):
        return TreePair(self.right.T, self.left.T, {(v,u): w for (u,v),w in self.terms.items()})

    def __getitem__(self, ij):
        i, j = ij
        xs = list(_path(self.left, self.left.rows[i]))
        ys = list(_path(self.right, self.right.cols[j]))
        return sum(self.terms.get((x,y), 0) for x in xs for y in ys)
