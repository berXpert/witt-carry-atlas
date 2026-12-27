"""Reconstruct the differential selector from grandparent rows."""
from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parents[1]
support = run_path(str(root/'support/check.py'))
machine = run_path(str(root/'decoder/deep.py'))['machine']


def valuation(row):
    return next((i for i,x in enumerate(row) if i%3 and x),len(row))


def grand():
    step,read,base = machine(272)
    hits = Counter()
    quiet = []

    def visit(w,state):
        if len(w) == 9:
            h = valuation(read(state))
            hits[h] += 1
            if h == 273:
                quiet.append((n,w))
            return
        kids = step(state)
        for i in (1,2):
            visit(w+str(i), kids[i])

    for n in range(200):
        visit('',base)
        nxt = step(base)[0]
        if nxt == base:
            break
        base = nxt
    else:
        raise ValueError('zero chain still open')
    print('fixed row at',n,'prefixes',sum(hits.values()))
    print('first noncube index, sentinel 273',sorted(hits.items()))
    print('silent',quiet)
    assert n == 131 and len(quiet)==4 and all(n == 0 for n,_ in quiet)
    pair = run_path(str(root/'arcs/check.py'))['ghost_reader'](277)
    for n,w in quiet:
        assert valuation(pair(w)[0]) == 277
    print('all four first noncube indices verified at 277')
    return {w for n,w in quiet}


def exception(A,B):
    G,F = support['read'](A,B)
    return (G[0]+G[1])%3 == G[2] == F[1] == F[2] == 0


def early(quiet):
    # Project only the first three entries of both grandparent lists.
    data = {w: (A,B) for w,A,B in support['histories'](4)}
    states = {(A[0],B[0],*A[1:3],*B[1:3]) for A,B in data.values()}
    forbidden = set()
    for x,s,a in product([1,2],repeat=3):
        l = (-x-a-s)%3
        t = (s-a*x*l)%3
        forbidden.add((x,(s+a)%3,l,t,t,-a*x*t%3))
    assert states.isdisjoint(forbidden)
    print('grandparent states',len(states),'excluded',sorted(forbidden))

    answers = set()
    for w in sorted(quiet):
        A,B = data[w]
        assert A[:3] == (2,1,0) and B[0] and B[:3] == (B[0],B[0],0)
        a = b = 3-B[0]
        X,Y = support['step'](A,B,a,b)
        assert Y[0] == b and exception(X,Y)
        g,e = support['read'](X,Y)
        answers.add((Y[0], *g[:3], *e[1:3]))
    print('exceptional (s,u,v,w,r,p)',sorted(answers))

    for j in (5,6):
        counts = Counter()
        witness = None
        for w,A,B in support['histories'](j):
            if B[0] and exception(A,B):
                same = B[0] == int(w[-1])
                counts[same] += 1
                if not same and witness is None:
                    witness = w
        print('level',j,'predicate counts matching / opposite',counts[True],counts[False],
              'first failure',witness)
        assert (witness is None) == (j==5)
    # Test the scaled cutoff directly on the next-level counterexample.
    pair = run_path(str(root/'arcs/check.py'))['ghost_reader'](2274)
    A,B = pair(witness)
    assert not any(A[:1458]) and A[1458] and not any(B[:2275])
    assert valuation(A) == 2275
    print('next-level witness A has no noncube through',2274)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    early(grand())
