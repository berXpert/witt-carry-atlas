"""All paths to directed depth-54 ties via the complete finite row product."""
from collections import deque, defaultdict
from pathlib import Path
from runpy import run_path
import zlib

HERE = Path(__file__).resolve().parent
audit = run_path(str(HERE.parent / "spectra/audit.py"))
arc = run_path(str(HERE.parent / "arcs/check.py"))
first, power = arc["first"], arc["power"]


def test(g, e):
    # Remove 54 from g, 126 from E and 378 from H.
    if any(e[:126]):
        m, c = first(e)
        assert 108 < m < 126
        return 3*m-162, -c*first(g)[1]
    a, b = g[54:81], e[126:135]
    p, q = power(a, 7, 3), power(a, 5, 3)
    for j in range(27):
        mixed = sum(q[j-18-i]*b[i] for i in range(j-17))
        h = (p[j] + (b[j//3] if j%3 == 0 else 0) + mixed) % 3
        if h:
            return 216+j, first([-a[0]*h])[1]
    return 243, 0


def main():
    graph, parents, _ = audit["load"]()
    targets = {i for i,r in enumerate(graph) if r[:2] == (54,108)}
    assert 397 in targets and len(targets) == 11
    live = set(targets)
    stack = list(live)
    for i in stack:
        stack.extend(parents[i]-live)
        live.update(parents[i])
    m = audit["native_machine"]()(134)

    def key(i, rows):
        return i, zlib.compress(b"".join(map(bytes,rows)),1)

    seen = {key(0,m.root)}
    queue = deque([(0,m.root,"")])
    examples = defaultdict(dict)
    classes = defaultdict(dict)
    count = 0
    while queue:
        i, rows, w = queue.popleft()
        kids = m.step(rows)
        assert m.labels(rows,kids) == tuple(min(135,x) for x in graph[i][:2])
        if i in targets:
            count += 1
            assert w[-1] != "0"
            a = m.lift(rows[0])
            z = m.lift(kids[0][0])
            t = (z[108]-a[108]) % 3
            assert t in (1,2)
            g = [t*x % 3 for x in z]
            e = [t*x % 3 for x in m.lift(kids[t][0])]
            assert first(g)[0] == 54 and not any(e[:109])
            j,c = test(g,e)
            if i == 397:
                assert j <= 240
                for r in range(25):
                    for h in range(9):
                        key0 = bytes(g[54:55+r])+bytes(e[108:127+h])
                        classes[r,h,key0].setdefault((j,c),w)
            examples[i].setdefault((t,j,c),w)
        for b,n in enumerate(graph[i][2:]):
            if n in live:
                k = key(n,kids[b])
                if k not in seen:
                    seen.add(k)
                    queue.append((n,kids[b],w+str(b)))
        assert len(seen) < 1500000
    assert set(examples)==targets
    print("live",len(live),"states",len(seen),"terminal",count)
    for signed in [False, True]:
        failures = {}
        for (r,h,_), results in classes.items():
            if len({key if signed else key[0] for key in results}) > 1:
                failures.setdefault((r,h),results)
        for r in range(25):
            for h in range(9):
                if (r,h) in failures:
                    continue
                if (r and (r-1,h) not in failures) or (h and (r,h-1) not in failures):
                    continue
                print("signed" if signed else "order", r,h,
                      failures.get((r-1,h)), failures.get((r,h-1)))
    for i in sorted(targets):
        for (t,j,c),w in sorted(examples[i].items()):
            print(i,t,j,c,w)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
