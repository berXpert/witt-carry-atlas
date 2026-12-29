"""Check preorder query certificates against all live candidate sets."""
from collections import Counter
from pathlib import Path
import re

import numpy as np


def queries(name, width):
    for s in Path(name + '.txt').read_text().split():
        assert re.fullmatch(r'\d+([+-]\d+)?', s)
        q = tuple(map(int, re.findall(r'[+-]?\d+', s)))
        assert len(q) <= width and all(0 < abs(i) < 675 for i in q)
        yield q


def tree(name, rows, budget, width, mixed=False):
    # A matches every answer. B has already used the substitution.
    # The erasure fallback takes only A, with one question reserved for a retry.
    stream = queries(name, width)
    slots = set()
    empty = np.array([], dtype=int)

    def read(a, b, r, fallback=False):
        if len(a) + len(b) <= 1:
            if len(a):
                return int(a[0])
            return int(b[0]) if len(b) else None
        assert r > 0
        q = next(stream)
        slots.update(map(abs, q))
        y = sum((1 if i > 0 else -1) * rows[:, abs(i)] for i in q) % 3
        kids = []
        for v in range(3):
            ok = y[a] == v
            wrong = empty if fallback else np.concatenate((b[y[b] == v], a[~ok]))
            kids.append(read(a[ok], wrong, r - 1, fallback))
        if mixed and not fallback and len(a):
            kids.append(read(a, empty, r - 2, True))
        return q, kids

    root = read(np.arange(len(rows)), empty, budget)
    assert next(stream, None) is None

    # Independently inject faults, including faults after an early stop (padding).
    def run(i, x, error=-1, delta=0, lost=()):
        node = root
        terms = 0
        for h in range(budget):
            if not isinstance(node, tuple):
                break
            q, children = node
            terms += len(q)
            if h in lost:
                if h == lost[0]:
                    node = children[3]
                continue
            value = sum(int(x[abs(j)]) * (1 if j > 0 else -1) for j in q)
            node = children[(value + (delta if h == error else 0)) % 3]
        assert node == i, (name, i, error, delta, lost, node)
        return terms

    costs = Counter()
    for i, x in enumerate(rows):
        costs[run(i, x)] += 1
        for j in range(budget):
            for delta in (1, 2):
                costs[run(i, x, j, delta)] += 1
            if mixed:
                costs[run(i, x, lost=(j,))] += 1
                for k in range(j):
                    costs[run(i, x, lost=(k, j))] += 1
    print(name, 'verified', sum(costs.values()), 'slots', len(slots), 'max terms', max(costs))


def invariant(signed):
    stream = queries('invariant7', 1)
    depths = Counter()
    slots = set()

    def visit(ids, sign, depth):
        labels = ids % 1024
        if len(set(labels)) <= 1:
            depths[depth] += len(ids)
            return
        assert depth < 7
        j, = next(stream)
        slots.add(j)
        v = signed[ids, j]
        if j % 2:
            sign = np.where(sign == 0, v, sign)
            v = v * sign % 3
        for k in range(3):
            visit(ids[v == k], sign[v == k], depth + 1)

    visit(np.arange(len(signed)), np.zeros(len(signed), dtype=int), 0)
    assert next(stream, None) is None
    print('invariant both signs', sorted(depths.items()), 'slots', len(slots))


def obstruction(x):
    # For each viable slot exhibit one adversarial answer and a smaller obstruction.
    def block(a, b, r, plan):
        def counts(z):
            return np.array([(z == h).sum(0) for h in range(3)])
        w = len(a) + (2*r-2)*counts(x[a]) + counts(x[b])
        viable = np.flatnonzero(w.max(0) <= 3**(r-1)).tolist()
        assert viable == sorted(plan)
        print('pure', r, len(a), len(b), int(w.max(0).min()), viable)
        for j, (v, subplan) in plan.items():
            yes = x[a, j] == v
            block(a[yes], np.concatenate((a[~yes], b[x[b, j] == v])), r-1, subplan)

    ids = np.arange(len(x))
    block(ids, ids[:0], 9, {620: (2, {}), 650: (0, {}), 674: (2, {}),
                            662: (0, {674: (2, {596: (2, {})})})})
