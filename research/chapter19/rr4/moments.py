"""Six-step propagation of bounded-degree moments. No word table required."""
from collections import defaultdict
from itertools import product
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError('enable assertions')

rr3 = run_path(str(Path(__file__).resolve().parents[1]/'rr3/moments.py'))
independent, advance = rr3['independent'], rr3['advance']


def propagate(x,k,d):
    states = {(-x)%3:[(0,)*(2*k)]}
    for j in range(6):
        candidates = defaultdict(set)
        for beta,rows in states.items():
            for a,b in product((1,2),repeat=2):
                z = (beta-a)%3
                if j==5 and not z:
                    continue
                candidates[z].update(advance(p,x,z,a,b,k) for p in rows)
        states = {z:independent(sorted(ps),d) for z,ps in candidates.items()}
    return states


def predict():
    for x,k in product((1,2),range(1,7)):
        done = set()
        ranks = {1:[],2:[]}
        for d in range(4*k+2):
            for s,rows in propagate(x,k,d).items():
                if s in done:
                    continue
                r = ranks[s]
                r.append(len(rows))
                if d and r[-1]==r[-2]:
                    done.add(s)
                    yield (x,s,k),(r,rows)
            if len(done)==2:
                break
        assert len(done)==2


if __name__=='__main__':
    for (x,s,k),(r,points) in predict():
        print(x,s,k,*r,flush=True)
