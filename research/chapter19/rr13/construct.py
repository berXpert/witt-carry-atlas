"""RR13. Compare the RR12 triples and write a basis dual to A, B, C."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('enable assertions')

here = Path(__file__).resolve().parent
directions = [v for v in product(range(3), repeat=3) if next(filter(bool,v),0)==1]


def load():
    lines = (here.parent/'rr12/rows.txt').read_text().splitlines()
    assert len(lines)==len(directions)==13
    rows = []
    for line in lines:
        row = {p:int(w) for p,w in (term.split(':') for term in line.split())}
        assert len(row)==len(line.split())
        rows.append(row)
    return rows


def combine(coeff,rows):
    out = {}
    for t,row in zip(coeff,rows):
        for p,w in row.items():
            out[p] = (out.get(p,0)+t*w)%3
    return {p:w for p,w in out.items() if w}


def independent(triple):
    (a,b,c),(d,e,f),(g,h,i) = triple
    return (a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g))%3 != 0


def aligned(old):
    # RR12 rows 5, 3 minus 1, and 1 have pairings 100, 010, 001.
    return old[4],combine((1,-1),(old[2],old[0])),old[0]


def compare(old,rows):
    options = [(frozenset().union(*(old[i] for i in idx)),idx)
               for idx in combinations(range(13),3)
               if independent([directions[i] for i in idx])]
    best = min(len(s) for s,_ in options)
    winners = [(s,i) for s,i in options if len(s)==best]
    print('independent triples',len(options),'minimum',best,'minimizers',len(winners))
    print('first minimizing rows',*(i+1 for i in winners[0][1]))
    print('distinct minimizing unions',len(set(s for s,_ in winners)))
    union = set().union(*rows)
    assert union==winners[0][0] and len(union)==37
    print('union R G total',sum(p[1]=='0' for p in union),sum(p[1]!='0' for p in union),len(union))
    print('site multiplicities',sorted(Counter(sum(p in row for row in rows) for p in union).items()))
    print('ABC support RR12 excess')
    for abc,original in zip(directions,old):
        cost = len(combine(abc,rows))
        print(''.join(map(str,abc)),cost,len(original),cost-len(original))


if __name__=='__main__':
    old = load()
    rows = aligned(old)
    if sys.argv[1:]==['--compare']:
        compare(old,rows)
    else:
        for row in rows:
            print(' '.join(f'{p}:{w}' for p,w in sorted(row.items())))
