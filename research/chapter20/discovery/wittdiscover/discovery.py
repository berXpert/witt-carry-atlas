"""Budgeted search and a separate never-reused validation phase."""
from dataclasses import dataclass
from math import expm1, log
from operator import index
from random import Random, SystemRandom
from typing import Optional

import numpy as np

from . import arithmetic, cross, digital, kron, lowrank, partial, tree
from .model import Constant, Matrix


@dataclass(frozen=True)
class Report:
    model: Optional[Matrix]
    status: str
    fit_queries: int
    checked: int = 0
    reason: str = ""
    witness: Optional[tuple] = None

    @property
    def queries(self):
        return self.fit_queries + self.checked

    def error_bound(self, confidence=0.95):
        """One-sided bound on the fraction of disagreements outside the training set.

        Requires a fixed deterministic oracle and an independent random holdout.
        A public fixed seed is only a reproducible replay of that experiment.
        """
        if not 0 < confidence < 1:
            raise ValueError("confidence must be strictly between zero and one")
        if self.status == "exact":
            return 0.0
        if self.status != "sampled":
            raise ValueError("no accepted model")
        return -expm1(log(1-confidence)/self.checked)


class _Budget(Exception):
    pass


class _Training:
    def __init__(self, source, limit):
        self.source = source
        self.limit = limit
        self.cache = {}

    @property
    def remaining(self):
        return self.limit - len(self.cache)

    def __call__(self, i, j):
        if (i,j) not in self.cache:
            if self.remaining <= 0:
                raise _Budget
            self.cache[i,j] = index(self.source(i,j))
        return self.cache[i,j]


def _candidates(n, get, rng, full):
    # Include probes on rare subspaces (diagonal, axes, adjacent positions).
    pairs = [(0,0), (0,1), (1,0), (1,1), (n-1,n-1), (n-1,0), (0,n-1)]
    for _ in range(8):
        i = rng.randrange(n)
        pairs.extend(((i,i), (i,(i+1) % n), (0,i), (i,0)))
    pairs.extend((rng.randrange(n), rng.randrange(n)) for _ in range(32))
    pairs = tuple(dict.fromkeys(pairs))
    values = {get(*p) for p in pairs}
    if len(values) == 1:
        # Insufficient evidence for a very sparse matrix in sampling mode.
        if full:
            yield Constant(n, next(iter(values)))
        return
    yield from digital.proposals(n, get)
    yield kron.fit(n, get, pairs)
    yield from arithmetic.proposals(n, get, pairs, get.limit)
    if n <= min(1_000_000, get.limit):
        yield tree.fit(n, get)
        yield cross.fit_cross(n, get)
        yield partial.fit(n, get)
    if n <= min(50000, get.limit):
        yield lowrank.fit(n, get, pairs)


def _challenge(rule, get, rng):
    """Stress rare parts of a proposed model *before* selecting and freezing it."""
    n = rule.shape[0]
    if rule.kind == "digital":
        b = rule.radix
        for k in rule.order:
            i = rng.randrange(n)
            p = b**k
            x = i//p % b
            j = i + ((x+1) % b - x)*p
            if rule[i,j] != get(i,j):
                return False
    elif rule.kind == "kronecker":
        # A random entry may be zero almost surely. Also probe within support.
        support = [[(i,j) for i,row in enumerate(block) for j,x in enumerate(row) if x]
                   for block in rule.factors]
        for _ in range(16):
            i = j = 0
            for b, pairs in zip(rule.radices, support):
                x,y = rng.choice(pairs)
                i, j = b*i+x, b*j+y
            if rule[i,j] != get(i,j):
                return False
    elif rule.kind == "unit-orbit":
        d = 1
        while d < n:
            for _ in range(4):
                i, j = d*rng.randrange(n//d), d*rng.randrange(n//d)
                if rule[i,j] != get(i,j):
                    return False
            d *= 3
    return True


def _fresh(n, cache, count, rng):
    """Uniform without replacement on the complement of all training probes."""
    total = n*n
    if 2*len(cache) > total:
        rest = ((i,j) for i in range(n) for j in range(n) if (i,j) not in cache)
        yield from rng.sample(list(rest), count)
        return
    # A lazy Fisher-Yates permutation of the full integer address interval.
    swap = {}
    while count:
        r = rng.randrange(total)
        total -= 1
        p = divmod(swap.get(r,r), n)
        swap[r] = swap.get(total,total)
        if p not in cache:
            yield p
            count -= 1


def _input(source, n):
    if callable(source):
        if n is None:
            raise ValueError("give the row count n for an entry callable")
        return index(n), source
    if not hasattr(source, "shape"):
        source = np.asarray(source, dtype=object)
    if len(source.shape) != 2 or source.shape[0] != source.shape[1]:
        raise ValueError("expected a square matrix")
    side = index(source.shape[0])
    if n is not None and index(n) != side:
        raise ValueError("n differs from the supplied shape")
    return side, lambda i,j: source[i,j]


def discover(source, n=None, *, verify="auto", budget=None, checks=512, seed=None):
    """Find a compact representation of a fixed square integer matrix.

    Provide an array, an object with .shape and [i,j], or f(i,j) and n.
    The budget counts distinct entries including validation. Accepted models
    never query the source again. 'auto' scans up to 1,048,576 entries fully
    when budget permits, and samples above that. Use 'full' to require proof
    for this finite table, or 'sample' for a held-out test.
    """
    n, read = _input(source, n)
    if n < 2 or verify not in ("auto", "full", "sample"):
        raise ValueError("require n >= 2 and verify='auto', 'full' or 'sample'")
    total = n*n
    checks = index(checks)
    # Very long virtual axes get a small fixed budget. A learned permutation
    # of *records* can require storage proportional to n.
    default = min(2_000_000, max(4096, 12*n*n.bit_length())) if n <= 1_000_000 else 4096
    if total <= 2**20 or verify == "full" and total <= 2_000_000:
        default = total
    budget = min(total, default if budget is None else index(budget))
    if checks < 1 or budget < 1:
        raise ValueError("checks and budget must be positive")
    full = verify == "full" or (verify == "auto" and total <= 2**20 and budget == total)
    if full and budget < total:
        raise ValueError("full verification needs a budget of n*n")
    limit = budget if budget == total else budget - checks
    if limit <= 0:
        return Report(None, "budget", 0, reason="no training budget after reserving checks")
    get = _Training(read, limit)
    train_rng = SystemRandom() if seed is None else Random(index(seed))
    try:
        for rule in _candidates(n, get, train_rng, full):
            if rule is not None and rule.slots < total and all(
                    rule[p] == v for p,v in get.cache.items()) and _challenge(rule, get, train_rng):
                break
        else:
            if limit < n <= 1_000_000:
                return Report(None, "budget", len(get.cache), reason="record-based fits need more probes")
            return Report(None, "rejected", len(get.cache), reason="no compact fit to training entries")
    except _Budget:
        return Report(None, "budget", len(get.cache), reason="training budget exhausted")

    # Freeze a single candidate. Never refit on a failed holdout.
    fit = len(get.cache)
    if full or total - fit <= checks:
        validation = ((i,j) for i in range(n) for j in range(n) if (i,j) not in get.cache)
        status = "exact"
    else:
        rng = SystemRandom() if seed is None else Random(f"validation:{index(seed)}")
        validation = _fresh(n, get.cache, checks, rng)
        status = "sampled"
    checked = 0
    for i,j in validation:
        checked += 1
        truth, predicted = index(read(i,j)), rule[i,j]
        if truth != predicted:
            return Report(None, "rejected", fit, checked, f"{rule.kind} failed validation",
                          (i, j, truth, predicted))
    return Report(Matrix(rule, status), status, fit, checked)
