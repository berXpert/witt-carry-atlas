"""Audit consecutive RR14 triples with the RR13 verifier and line inversion."""
from argparse import ArgumentParser
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations_with_replacement, product
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("enable assertions")

root = Path(__file__).resolve().parents[2]
rr13 = run_path(str(root / "rr13/review/check.py"))
directions = [v for v in product(range(3), repeat=3) if next(filter(bool, v), 0)==1]
labels = ["".join(map(str, v)) for v in directions]
minimum = [6 if d=="100" else 11 if d[0]=="1" and d[2]!="0" else 8 for d in labels]
assert len(labels)==13 and sum(minimum)==120
lines = [[i for i, d in enumerate(directions) if not rr13["dot"](d, p)] for p in directions]


def candidates():
    allowed = {}
    for allocation in combinations_with_replacement(range(13), 6):
        excess = tuple(allocation.count(i) for i in range(13))
        grid = [g+e for g,e in zip(minimum, excess)]
        # The line orthogonal to p misses exactly those sites of type p.
        totals = [sum(grid[i] for i in line) for line in lines]
        if any(s>42 or s%3 for s in totals):
            continue
        multiplicity = [14-s//3 for s in totals]
        assert sum(multiplicity)==14
        assert all(14-sum(multiplicity[j] for j in line)==grid[i]
                   for i,line in enumerate(lines))
        allowed[excess] = multiplicity
    assert len(allowed)==31
    return allowed


def normalize(v):
    t = next(filter(bool,v))
    return tuple(t*x%3 for x in v)


def audit(path):
    rows = path.read_text().splitlines()
    assert rows and len(rows)%3==0
    allowed = candidates()
    image = {key: int(depth)==32808 for key,depth,_,_ in
             (line.split() for line in (root / "rr8/image/rows.txt").read_text().splitlines())}
    seen = set()
    print("31 allocations checked by inversion")
    with TemporaryDirectory() as tmp:
        triple = Path(tmp)/"triple.txt"
        for n in range(0,len(rows),3):
            part = rows[n:n+3]
            triple.write_text("\n".join(part)+"\n")
            with redirect_stdout(StringIO()):
                rr13["audit"](triple)
            tests = [rr13["parse"](line) for line in part]
            sites = set().union(*tests)
            grid = [p for p in sites if image[p]]
            assert len(sites)==37 and len(grid)==14
            counts = Counter(normalize([row.get(p,0) for row in tests]) for p in grid)
            costs = [sum(m for p,m in counts.items() if rr13["dot"](p,d)) for d in directions]
            excess = tuple(c-g for c,g in zip(costs,minimum))
            assert excess not in seen and excess in allowed
            assert allowed[excess]==[counts[p] for p in directions]
            seen.add(excess)
            print("triple",n//3+1,"grid excess",*(f"{d}+{e}" for d,e in zip(labels,excess) if e))
    print("distinct witnessed allocations",len(seen),"vanishing moments",70928*len(seen))


if __name__=="__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("rows", nargs="?", type=Path, default=root / "rr14/rows.txt")
    audit(parser.parse_args().rows)
