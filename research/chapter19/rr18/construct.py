"""RR18. Rotate weights on antipodal pairs of lines to realize each allowed omission."""
from collections import defaultdict
from itertools import product
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError('enable assertions')

root = Path(__file__).resolve().parent.parent
bases = run_path(str(root/'rr17/construct.py'))['bases']
F = range(3)


def origin(p):
    return p[:14]+(0,)+p[15:29]+((p[14]+p[29])%3,)


def negate(p):
    return tuple(-v%3 for v in p)


def token(p,delta,v):
    # Translate along d, retaining the original weight.
    q = p[:14]+((p[14]+delta)%3,)+p[15:29]+((p[29]-delta)%3,)
    return ''.join(map(str,q))+':'+str(v)


def extensions(seed):
    # Each key is the intercept with x=1 in a pair of opposite lines.
    groups = defaultdict(list)
    for p in sorted(set().union(*seed)):
        g = origin(p)
        groups[g if g[0]==1 else negate(g)].append(p)
    assert len(groups)==8
    moments = {}
    pieces = {}
    for g,pts in groups.items():
        plus,minus = ([p for p in pts if p[0]==x] for x in (1,2))
        assert plus and minus
        def first(ps):
            return tuple(sum(p[14]*row.get(p,0) for p in ps)%3 for row in seed)
        a,b,c = first(plus)
        assert a==0 and first(minus)==(0,-b%3,-c%3)
        moments[g] = (b,c)
        allowed = (0,) if not g[1] and g[15]==1 and g[20] else F
        pieces[g] = [tuple(' '.join(token(p,p[0]*r,row[p]) for p in pts if p in row)
                           for row in seed) for r in allowed]
    # The two grid line pairs at D=x have independent B,C moments.
    grid = [g for g in groups if g[1] and (g[5]-g[22])%3==1]
    assert len(grid)==2
    rest = [g for g in groups if g not in grid]
    def total(keys,shifts):
        return tuple(sum(moments[g][j]*r for g,r in zip(keys,shifts))%3 for j in (0,1))
    solve = {total(grid,rs):rs for rs in product(F,repeat=2)}
    assert len(solve)==9
    # Fix the third grid pair. The equal-sign lines with w nonzero are incomplete.
    for rs in product(*(F if not g[1] and len(pieces[g])==3 else (0,) for g in rest)):
        b,c = total(rest,rs)
        shifts = rs+solve[-b%3,-c%3]
        chunks = [pieces[g][r] for g,r in zip(rest+grid,shifts)]
        yield tuple(' '.join(filter(None,row)) for row in zip(*chunks))


if __name__=='__main__':
    for seed in bases():
        for triple in extensions(seed):
            print(*triple,sep='\n')
