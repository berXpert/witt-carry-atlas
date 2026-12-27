"""Third-scale unit-word test, independent of the clipped graph."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
from runpy import run_path
import gc

root = Path(__file__).resolve().parents[1]
arc = run_path(str(root / "arcs/check.py"))
contact = run_path(str(root / "scaling/transport.py"))["contact"]


def words():
    for head in product("12", repeat=6):
        pair = arc["ghost_reader"](1242)
        for tail in product("12", repeat=5):
            word = "".join(head + tail)
            yield word, *pair(word), *pair(word[:-1])
        del pair
        gc.collect()


def order(a):
    return next((i for i, x in enumerate(a) if x), len(a))


def measure():
    for word, a, b, x, y in words():
        if (order(a), order(b)) != (486, 972):
            continue
        assert (order(x),order(y)) == (324,486)
        s = b[972]
        assert s == x[324] and (y[648]-a[648]) % 3 == int(word[-1])
        g = bytes(s*x % 3 for x in a[486:729])
        e = bytes((s*x-y) % 3 for x, y in zip(b[972:], arc["power"](a,2,3)[972:]))
        assert order(e) >= 162
        val = min(Fraction(972+order(e),3),412) if any(e[:262]) else 412
        assert (e[240]-g[0]*g[240]) % 3 == s*x[404] % 3
        if word == "11112111112":
            assert s*x[404] % 3 == 2
        j, c = contact(g,e[:243])
        assert j < 2187 and c
        yield word, s, g, e, val, Fraction(j,9), c


# Indices relative to 486 for g and 972 for E.
slots = (0,162,216,234,240,242)


def cascade(g,e):
    assert all(i in slots for i,x in enumerate(g) if x)
    assert all(i in slots[1:] for i,x in enumerate(e[:243]) if x)
    for i,j in zip(slots, slots[1:] + (243,)):
        h = (g[i] + g[0]*e[i] + (e[j] if j < 243 else 0)) % 3
        if h:
            return Fraction(1944+i,9), arc["signed"](-g[0]*h % 3)
    raise ValueError("all slots silent")


def costs(table):
    from itertools import combinations
    from functools import lru_cache

    def sufficient(ids):
        proj = {}
        for x,y in table.items():
            if proj.setdefault(tuple(x[i] for i in ids),y) != y:
                return False
        return True

    for size in range(12):
        win = [ids for ids in combinations(range(11), size) if sufficient(ids)]
        if win:
            break

    @lru_cache(None)
    def depth(items):
        if len({table[x] for x in items}) == 1:
            return 0
        cost = 12
        for i in range(11):
            parts = defaultdict(list)
            for x in items:
                parts[x[i]].append(x)
            if len(parts) > 1:
                cost = min(cost, 1+max(depth(tuple(v)) for v in parts.values()))
        return cost

    print("profiles", len(table), "minimum fixed", win, "adaptive", depth(tuple(table)))


def sharp_pair():
    pair = arc["ghost_reader"](1239)
    def read(w):
        a,b = pair(w)
        s = b[972]
        g = [(i+j)*s % 3 for i,j in zip(a,b)]
        e = [(j*s-i) % 3 for i,j in zip(arc["power"](a,2,3),b)]
        return s,g,e

    s,g,e = read("12221121222")
    t,h,f = read("12221221111")
    assert s == t and order(e) == order(f) == 1233
    assert g[:729] == h[:729] and g[729] != h[729]
    assert e[:1239] == f[:1239] and e[1239] != f[1239]
    print("sharp pair", s, g[729], h[729], e[1233], e[1239], f[1239])


def main():
    sharp_pair()
    groups = [defaultdict(dict) for _ in range(7)]
    table, counts = {}, Counter()
    for word,s,g,e,val,j,c in measure():
        assert len(e) == 271 and cascade(g,e) == (j,c)
        counts[str(j)] += 1
        key = tuple(g[i] for i in slots) + tuple(e[i] for i in slots[1:])
        assert table.setdefault(key,(j,c)) == (j,c)
        five = g[0],g[162],g[234],e[162],e[216]
        eight = five + (s,g[216],val)
        keys = [five,eight,(s,g,e[:243],val),(s,g,e[:262]),
                (s,g,e[:270]),(s,g,e),(s,g,e[:243],order(e))]
        for i,k in enumerate(keys):
            groups[i][k].setdefault((j,c) if i==0 else word[-1],word)
        if word in ("11112111112","12121111122","12211212111"):
            print(word,s,five,j,c)
    print("ties",sum(counts.values()),"spectrum",sorted(counts.items()))
    for group in groups:
        bad = [d for d in group.values() if len(d)>1]
        print(len(group),len(bad),bad[:2])
    costs(table)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
