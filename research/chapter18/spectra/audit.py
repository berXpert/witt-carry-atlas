"""All-length product replay at the archived scales. No word-length bound."""
from collections import deque
from fractions import Fraction
from pathlib import Path
from runpy import run_path
import ctypes
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[3]
Machine = run_path(str(ROOT / "exploration/coverage08.py"))["Machine"]
signed = run_path(str(ROOT / "research/chapter18/returns/check.py"))
first, power = signed["first"], signed["unit_power"]


class Native(Machine):
    """Use the same rows and scalar tables with a dense multiplication loop."""
    def __init__(self, k):
        super().__init__(k)
        assert self.mod <= 243 and k <= 242
        self.delta_bytes = b"".join(bytes(row) for block in self.delta for row in block)

    def step(self, rows):
        self.lift(rows[0])  # Require exact divisibility before integer division.
        n = self.k + 1
        size = self.length * n
        raw = b"".join(bytes(row) for row in rows)
        output = ctypes.create_string_buffer(3*size)
        self.compute(self.s, n, self.length, self.delta_bytes, raw, output)
        data = output.raw
        return tuple(tuple(data[i:i+n] for i in range(j, j+size, n))
                     for j in range(0, 3*size, size))


def native_machine():
    with TemporaryDirectory() as scratch:
        library = Path(scratch) / "transition.so"
        subprocess.run(["c++", "-std=c++17", "-O3", "-shared", "-fPIC",
                        str(Path(__file__).with_name("transition.cpp")),
                        "-o", str(library)], check=True)
        Native.compute = ctypes.CDLL(str(library)).compute
        Native.compute.argtypes = [ctypes.c_int]*3 + [ctypes.c_void_p]*3
        Native.compute.restype = None
    return Native


def load():
    graph = [tuple(map(int, line.split())) for line in
             (ROOT / "ternary/pairs/pairs243.txt").read_text().splitlines()]
    parents = [set() for _ in graph]
    for i, (d, e, z, a, b) in enumerate(graph):
        assert 1 <= d <= 244 and 1 <= e <= 244
        for j in (z, a, b):
            assert 0 <= j < len(graph)
            parents[j].add(i)
    paths = {0: ""}
    queue = [0]
    for i in queue:
        for digit, j in enumerate(graph[i][2:]):
            if j not in paths:
                paths[j] = paths[i] + str(digit)
                queue.append(j)
    assert len(queue) == len(graph)
    print("reachable", len(queue), "edges", 3 * len(queue))
    return graph, parents, paths


def contacts(A, B, d, e, h):
    (x, alpha), (y, beta) = first(A), first(B)
    assert (x, y) == (d, e) and 8*d == 7*e
    u = power(A[:d+h+1], d, alpha, 8)
    v = power(B[:e+h+1], e, beta, 7)
    assert len(u) == len(v) == h+1
    for sign in (-1, 1):
        j, lead = first([beta*q - sign*p for p, q in zip(u, v)])
        assert (j > 0) == (sign == beta)
        yield alpha, beta, sign, j, 8*d+j, lead, Fraction(j, d)


def product_at(graph, parents, d, e, h, machine):
    targets = {i for i, row in enumerate(graph) if row[:2] == (d, e)}
    live = set(targets)
    queue = list(live)
    for i in queue:
        queue.extend(parents[i] - live)
        live.update(parents[i])
    assert 0 in live and e+h <= 243
    m = machine(e+h)
    # Compact exact keys for all rows. At these cutoffs 3*S <= 243.
    def key(i, rows):
        return i, b"".join(bytes(row) for row in rows)
    seen = {key(0, m.root)}
    todo = deque([(0, m.root, "")])
    count = edges = 0
    hits = {}
    while todo:
        i, rows, word = todo.popleft()
        children = m.step(rows)
        assert m.labels(rows, children) == tuple(min(m.k+1, x) for x in graph[i][:2])
        if i in targets:
            assert word
            count += 1
            A = m.lift(rows[0])
            A0 = m.lift(children[0][0])
            B = tuple((y-x) % 3 for x, y in zip(A, A0))
            for record in contacts(A, B, d, e, h):
                hits.setdefault(record, word)
        for digit, (j, child) in enumerate(zip(graph[i][2:], children)):
            if j in live:
                edges += 1
                k = key(j, child)
                if k not in seen:
                    seen.add(k)
                    todo.append((j, child, word + str(digit)))
    m.correction.cache_clear()
    print(d, e, "K", m.k, "targets", len(targets), "live", len(live),
          "product", len(seen), "live_edges", edges, "terminal", count)
    for record, word in sorted(hits.items()):
        print(*record, word)
    return hits


if __name__ == "__main__":
    if not __debug__:
        sys.exit("enable assertions")
    if sys.argv[1:] not in ([], ["--native"]):
        sys.exit("usage: audit.py [--native]")
    machine = native_machine() if sys.argv[1:] else Machine
    graph, parents, paths = load()
    print("alpha beta lambda J I coeff rho shortest_word")
    for s in (1, 2, 3):
        product_at(graph, parents, 63*s, 72*s, 6, machine)
