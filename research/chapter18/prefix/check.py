"""All-length comparison at selected double-zero precursors."""
from collections import deque
from pathlib import Path
from runpy import run_path
import sys
import zlib

HERE = Path(__file__).resolve().parent
audit = run_path(str(HERE.parent / "spectra/audit.py"))
power = run_path(str(HERE.parent / "arcs/check.py"))["power"]
first = audit["first"]


def measure(m, rows, children, s):
    h = 26 if s == 18 else 4*s//3
    a, x = m.lift(rows[0]), m.lift(children[0][0])
    d, alpha = first(a)
    e, beta = first(x)
    assert (d, e) == (13*s, 12*s)
    # Use Frobenius before padding. Only every third index contributes.
    p = power([v*beta % 3 for v in x[e:e+h+1]], 26, 3)
    q = power([v*alpha % 3 for v in a[d:d+h//3+1]], 8, 3)
    assert len(p) == h+1 and len(q) == h//3+1
    diff = [(v-(0 if i % 3 else q[i//3])) % 3 for i, v in enumerate(p)]
    assert any(diff), 'comparison unresolved'
    return first(diff)


def scan(graph, parents, machine, s):
    h = 26 if s == 18 else 4*s//3
    cap = max(12*s+h, 13*s+h//3)
    m = machine(cap)
    targets = {i for i, r in enumerate(graph) if r[:2] == (13*s, 12*s)}
    assert len(targets) == 1
    live = set(targets)
    queue = list(live)
    for i in queue:
        queue.extend(parents[i]-live)
        live.update(parents[i])

    def key(i, rows):
        return i, zlib.compress(b"".join(map(bytes, rows)), 1)

    seen = {key(0, m.root)}
    todo = deque([(0, m.root, "")])
    hits = {}
    count = 0
    while todo:
        i, rows, word = todo.popleft()
        children = m.step(rows)
        assert m.labels(rows, children) == tuple(min(cap+1, x) for x in graph[i][:2])
        if i in targets:
            count += 1
            hits.setdefault(measure(m, rows, children, s), word)
        for digit, j in enumerate(graph[i][2:]):
            if j not in live:
                continue
            child = children[digit]
            k = key(j, child)
            if k not in seen:
                seen.add(k)
                todo.append((j, child, word + str(digit)))

    print("scale", s, "cap", cap, "live", len(live), "states", len(seen), "terminal", count)
    for (j, c), v in sorted(hits.items()):
        print(s, j, c, v)
    sys.stdout.flush()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    graph, parents, _ = audit["load"]()
    machine = audit["native_machine"]()
    for s in (list(map(int, sys.argv[1:])) or [3, 6, 9, 15, 18]):
        assert s in (3, 6, 9, 15, 18)
        scan(graph, parents, machine, s)
