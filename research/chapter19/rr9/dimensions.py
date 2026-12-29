"""Assemble RR9 dimensions and check sign costs, complementary degrees and RR8."""
from ast import literal_eval
from collections import Counter
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError('enable assertions')
base = Path(__file__).resolve().parents[1]
# Cumulative ranks of readings supported off the large grid.
R = (0,6,30,71,108,127,132)
E = (0,5,17,30,37,39)
O = (1,6,14,22,26,27)


def rank(seq,d):
    return 0 if d<0 else seq[min(d,len(seq)-1)]


def box(bits):
    weights = Counter(sum(e) for e in product(*([range(2)]*bits+[range(3)]*8)))
    return [sum(weights[k] for k in range(d+1)) for d in range(17+bits)]


def main():
    grid,half = box(2),box(1)
    def pooled(d):
        return rank(grid,d)+rank(R,d)
    def equal(d):
        return rank(half,d)+rank(E,d)
    def opposite(d):
        return rank(O,d)
    # Both independent calculations report the four sectors in lexicographic
    # order, then the pooled result (the review also includes sign types).
    checks = (equal,opposite,opposite,equal,pooled)
    residual = [literal_eval(line.split('total ')[1])
                for line in (base/'rr9/residual/expected.txt').read_text().splitlines()
                if line.startswith('  total ')]
    review = [literal_eval(line[5:])
              for line in (base/'rr9/review/expected.txt').read_text().splitlines()
              if line.startswith('rank ')]
    assert len(residual)>=5 and len(review)>=7
    for fn,left,right in zip(checks,residual,review[:4]+[review[6]]):
        assert all(fn(d)==rank(left,d)==rank(right,d) for d in range(19))
    for line in (base/'rr8/filtration.txt').read_text().splitlines():
        if 'points' in line:
            sector = pooled if line.startswith('pooled') else (
                equal if line.startswith(('(1, 1)','(2, 2)')) else opposite)
        else:
            fields = line.split()
            assert sector(int(fields[0]))==int(fields[2])
    print('d grid extra pooled equal opposite separate cost dual excess')
    for d in range(-1,20):
        b = 17-d
        assert pooled(d)+pooled(b)==26376+rank(R,min(d,b))
        assert equal(d)+equal(16-d)==13161+rank(E,min(d,16-d))
        sep = 2*(equal(d)+opposite(d))
        assert sep>=pooled(d)
        print(d,rank(grid,d),rank(R,d),pooled(d),equal(d),opposite(d),sep,
              sep-pooled(d),26376-pooled(d),pooled(d)+pooled(b)-26376)
    assert pooled(17)==26375 and pooled(18)==26376


if __name__=='__main__':
    main()
