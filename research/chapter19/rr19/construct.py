"""RR19. Move an RR18 witness to any admissible set of six grid lines."""
from itertools import product
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

root = Path(__file__).resolve().parent.parent
rr17 = run_path(str(root/'rr17/construct.py'))
F = range(3)
free = (22,24,25,26,27,28)  # V offsets 6,12,15,18,21,24


def index():
    grid = {}
    for line in (root/'rr8/image/rows.txt').read_text().splitlines():
        key,h,_,_ = line.split()
        if h=='32808':
            p = tuple(map(int,key))
            grid[p[0],(p[5]-p[22])%3,p[8],tuple(p[i] for i in free),p[14]] = p
    assert len(grid)==4*3**8
    return grid


grid = index()


def transport(rows,j,s,c,r):
    """From the RR18 seed grid (j=1,s=1,c=0) in class (r,b)."""
    def move(p):
        if not p[1]:
            return p
        x,D,q = p[0],(p[5]-p[22])%3,p[8]
        X = j*x%3
        Q = (q-x+s*X)%3
        y = tuple((p[i]+X*v+(r*(Q-q) if i==26 else 0))%3
                  for i,v in zip(free,c))
        return grid[X,D,Q,y,p[14]]
    mapping = {p:move(p) for p in set().union(*rows)}
    return tuple({mapping[p]:v for p,v in row.items()} for row in rows)


def configurations():
    yield from product((1,2),F,product(F,repeat=6))


def samples():
    for allocation,r,b in product(F,repeat=3):
        base = rr17['build'](allocation,0,(1,1,1))
        seed = tuple({rr17['move'](p,2,r,b):v for p,v in row.items()} for row in base)
        for j,s,c in configurations():
            yield transport(seed,j,s,c,r)


if __name__=='__main__':
    tokens = {}
    for rows in samples():
        for row in rows:
            terms = []
            for p,v in row.items():
                if (p,v) not in tokens:
                    tokens[p,v] = ''.join(map(str,p))+':'+str(v)
                terms.append(tokens[p,v])
            print(' '.join(terms))
