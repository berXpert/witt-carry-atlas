"""RR11. Polarize the RR10 weights and select a minimum-support basis."""
from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")
here = Path(__file__).resolve().parent
rr10 = here.parent/'rr10'
lib = run_path(str(rr10/'construct.py'))
grid,blocks = lib['load']()
R = sum(blocks.values(),[])
F,units = lib['F'],lib['units']
insert,mask = lib['insert'],lib['mask']


def parse(line):
    return {tuple(map(int,t[:30])):int(t[-1]) for t in line.split()}


def tensor(x,d,a):
    # The first two ternary order-one factors in a 16-site row
    # are replaced by a diagonal sum. Holding all others fixed,
    # the opposite diagonal completes the original difference.
    ij = [i for i,t in enumerate(a) if t==1]
    assert len(ij) in (2,3)
    for slope in units:
        row = {}
        for p,q,t in product(units if x is None else (x,),
                             units if d is None else (d,),F):
            for b in ((0,1) if len(ij)==3 else (0,)):
                z = [0]*8
                z[ij[0]],z[ij[1]] = (2+t)%3,(2+slope*t)%3
                w = (p if x is None else 1)*(q if d is None else 1)
                if len(ij)==3:
                    z[ij[2]]=b
                    w*=2*b-1
                row[grid[p,q,tuple(z)]]=w%3
        yield row


def grid_rows():
    for x,d,k in [(1,None,3),(2,None,3),(None,1,3),(None,None,2)]:
        for a,row in zip(lib['patterns'](k),lib['tensors'](grid,x,d,k)):
            if len(row)==12:
                yield row
            else:
                pos,neg = tensor(x,d,a)
                assert all((pos.get(p,0)-neg.get(p,0))%3==row.get(p,0)
                           for p in row.keys()|pos.keys()|neg.keys())
                yield pos


def twenty():
    # Antipodal copies of a six-site residual and a four-site grid stencil.
    row = {}
    for w,t in product(F,units):
        p, = (p for p in R if p[0]==1 and p[15]==2 and p[20]==w and
              p[11]==0 and p[14]==t and (p[29]+t+w*w)%3==0)
        assert (p[29]+t+w*w)%3==0
        row[p]=t
    for y,t in product(units,repeat=2):
        p = grid[1,1,(0,y,0,0,0,0,0,(-1-y-t)%3)]
        assert p[14]==t
        row[p]=(-y*t)%3
    for p,w in list(row.items()):
        row[tuple(-i%3 for i in p)] = w
    assert len(row)==20
    return row


def main():
    old = [parse(line) for line in (rr10/'rows.txt').read_text().splitlines()]
    rows = old[:10]+list(grid_rows())
    assert len(rows)==382
    # Retain RR10's 24 short residual rows. Replace its box by a
    # further parallelogram of lines independent in the residual dual.
    span = {}
    for B in blocks.values():
        cols = lib['columns'](lib['evaluation'](B)[2],len(B))
        for w in lib['relations'](cols,range(len(B))):
            weights = {B[i]:v for i,v in lib['terms'](w)}
            insert(span,mask(weights.get(p,0) for p in R))
    def take(row):
        return insert(span,mask(row.get(p,0) for p in R))
    assert len(span)==28
    for row in old[383:407]:
        assert take(row)
    extra = next(row for row in lib['squares'](lib['families'](R)) if take(row))
    assert len(span)==53
    rows.extend([extra]+old[383:413]+[twenty(),old[413]])
    assert Counter(map(len,rows))=={12:412,15:1,20:1,24:1}
    for row in rows:
        lib['emit'](row)


if __name__=='__main__':
    main()
