"""RR20. Recover incidences from RR18 supports, then audit the full table."""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
from runpy import run_path
import sys

if not __debug__:
    raise RuntimeError('enable assertions')

root = Path(__file__).resolve().parents[2]
rr18 = run_path(str(root/'rr18/construct.py'))
sys.path.insert(0,str(root/'rr19'))
from complete import completions
from construct import configurations,transport

image = {p:int(h) for p,h,_,_ in
         (line.split() for line in (root/'rr8/image/rows.txt').read_text().splitlines())}
points = {p:tuple(map(int,p)) for p in image}
assert len(points)==26376


def D(p):
    return (p[5]-p[22])%3


def neg(p):
    return tuple(-i%3 for i in p)


def count():
    residual,grid = Counter(),Counter()
    placements = Counter()
    reps = {}
    for seed in rr18['bases']():
        for triple in rr18['extensions'](seed):
            A,B,C = [{points[t[:30]]:int(t[-1]) for t in line.split()} for line in triple]
            union = A.keys() | B.keys() | C.keys()
            R = [p for p in union if p[1]==0]
            assert len(union)==37 and len(R)==23
            # Recover the triple signs from the sites, ignoring the case index.
            signs = [p[0] for p in A if not p[1] and not p[14]]
            assert len(signs)==3
            S = sum(signs)%3
            variants = [set(A)]
            if not S:
                variants.append({neg(p) if p[1] else p for p in A})
            reps.setdefault(S,(A,B,C))
            placements[S] += len(variants)
            for variant in variants:
                G = [p for p in variant | B.keys() | C.keys() if p[1]]
                assert len(G)==14
                grid.update(D(p) for p in G)
                residual.update(R)
    print('placements by S',sorted(placements.items()))
    print('grid site counts by D before transport',sorted(grid.items()))
    moves = 3*sum(1 for _ in configurations())
    assert moves==13122 and sum(placements.values())*moves==2008846980
    # Every transported grid site occurs once at each target of equal D.
    counts = {key:grid[D(p)] if image[key]==32808 else moves*residual[p]
              for key,p in points.items()}
    totals = [sum(n for key,n in counts.items() if (image[key]==32808)==g) for g in (True,False)]
    assert totals==[2008846980*i for i in (14,23)]
    print('grid and residual sums',*totals)
    print('incidence and class size',sorted(Counter(counts.values()).items()))

    # Representatives are the first seed for each sign sum. Infer r from U18.
    for S,rows in sorted(reps.items()):
        B = rows[1]
        vals = {p[20]:p[11] for p in B if not p[1] and p[0]==1 and p[15]==2}
        r = 2*(vals[1]+vals[2])%3
        expected = Counter()
        for triple in list(completions(rows,S))[::3]:
            expected.update(D(p) for p in set().union(*triple) if p[1])
        direct = Counter()
        for j,s,c in configurations():
            for triple in completions(transport(rows,j,s,c,r),S):
                direct.update(p for p in set().union(*triple) if p[1])
        assert len(direct)==26244 and all(direct[p]==expected[D(p)] for p in direct)
        print('grid replay S',S,'D counts',sorted(expected.items()))
    return counts


if __name__=='__main__':
    parser = ArgumentParser()
    parser.add_argument('table',type=Path,nargs='?',default=root/'rr20/incidence.tsv')
    path = parser.parse_args().table
    counts = count()
    lines = path.read_text().splitlines()
    assert lines[0].split('\t')==['key','depth','piece','count']
    for line in lines[1:]:
        key,h,piece,n = line.split('\t')
        assert image[key]==int(h) and piece==('G' if image[key]==32808 else 'R')
        assert counts.pop(key)==int(n), key
    assert not counts
    print('all 26376 incidences agree')
