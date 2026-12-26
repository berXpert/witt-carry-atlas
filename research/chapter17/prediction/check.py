"""Replay signed ternary checks and the first changes after the flag cutoff."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys

chapter = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(chapter / 'localization'))
from predict import extend


def sparse(row):
    return {i: int(x) for i, x in enumerate(row) if x != '0'}


def rows(words):
    prefixes = {w[:12] for w in words}
    with open(sys.argv[1]) as seeds:
        for line in seeds:
            w, a, b = line.split()
            if w in prefixes:
                for x, flag, row in extend(w, sparse(a), sparse(b), 648, 1296, 18):
                    if x in words:
                        yield x, (flag, row)


pairs = {}
for line in (chapter / 'holdout/pairs.txt').read_text().splitlines():
    u, v, support = line.split()
    pairs[u, v] = tuple(map(int, support.split(',')))
words = {w for pair in pairs for w in pair}
data = dict(rows(words))
assert len(pairs) == 27 and len(data) == len(words) == 42
diffs = {}
for u, v in pairs:
    f, a = data[u]
    g, b = data[v]
    assert f != g and len(a) == len(b) == 27216
    d = {k: (x-y)%3 for k, (x,y) in enumerate(zip(a,b)) if x != y}
    assert tuple(k for k in d if k <= 26784) == pairs[u,v]
    diffs[u,v] = d


def checks(short):
    degrees = sorted(set().union(*short))
    for n in range(1, 4):
        solutions = {}
        for support in combinations(degrees, n):
            if not all(set(support).intersection(d) for d in short):
                continue
            signs = [(1,)+s for s in product((1,2), repeat=n-1)
                     if all(sum(x*d.get(k,0) for k,x in zip(support,(1,)+s))%3
                            for d in short)]
            solutions[support] = signs
        if any(solutions.values()):
            return solutions


C = (26568,26649,26784)
events = sorted({26784,27215} | {k for d in diffs.values() for k in list(d)[:4] if k>26784})
for K in events:
    short = [{k:v for k,v in d.items() if k<=K} for d in diffs.values()
             if sum(k<=K for k in d)<=3]
    assert all(len(set(C).intersection(d)) == 1 for d in short)
    copies = 4-min(map(len,short), default=4)
    best = checks(short) if short else {}
    print(K, sorted(Counter(map(len,short)).items()), 'copies', copies)
    for support, signs in best.items():
        print(' ', support, signs)
    if K == 26784:
        assert len(best) == 3 and sum(map(len,best.values())) == 8
        assert len(best[C]) == 4
    if short:
        assert any(best.values())
        pair = min(diffs,key=lambda p:sum(k<=K for k in diffs[p]))
        print(' shortest', *pair, {k:v for k,v in diffs[pair].items() if k<=K})

# Minimize the last new degree for a design with just three fresh readings.
def protects(extra):
    return all(len(pairs[p])+sum(k in d for k in extra)>=4 for p,d in diffs.items())


early = sorted({k for d in diffs.values() for k in d if 26784<k<=26865})
assert len(early)==4 and protects(early)
assert not any(protects(t) for t in combinations(early,3))
print('earliest full window needs all four',early)
common = sorted(set.intersection(*(set(d) for p,d in diffs.items() if len(pairs[p])==1)))
common = [k for k in common if k>26784]
triple = next((x,y,z) for j,z in enumerate(common)
              for x,y in combinations(common[:j],2) if protects((x,y,z)))
print('first fresh triple by final degree',triple)
