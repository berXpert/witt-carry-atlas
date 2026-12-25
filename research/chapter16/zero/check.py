"""Replay the certified last-run rule from the existing atlas1..atlas13 files."""
from pathlib import Path
import sys
from collections import Counter
from itertools import product


def replay(folder):
    # Classification reads depths through the last zero and the subsequent digits.
    depths = {'':1}
    states = {'':(2,4,True,0,0)}
    sums=Counter()
    misses=[]
    for n in range(1,14):
        counts=Counter()
        nxt={}
        dd={}
        with (Path(folder)/f'atlas{n}').open() as f:
            for digs in product('012',repeat=n):
                w=''.join(digs)
                u=w[:-1]
                h=depths[u]
                x,y,ok,l,b=states[u]
                d,e,p,q=map(int,next(f).split())
                if n < 13: dd[w]=d
                z=int(w[-1])
                x,y=min(y,(4 if z else 3)*h),min(3*x,(6 if z else 9)*h)
                if not z:
                    ok=x>2*d and y>4*d
                    l,b=0,0
                else:
                    b=z if not l else (b-z)%3 if l%2 else b
                    l+=1
                if n < 13: nxt[w]=x,y,ok,l,b
                sign=b if l%2 else 0
                obs=(p>q)+2*(q>p)
                if ok:
                    assert sign==obs, (w,sign,obs,x,y,d,e)
                    counts['certified']+=1
                    counts['ties']+=int(bool(sign))
                elif sign!=obs:
                    counts['errors']+=1
                    if len(misses)<4:misses.append(w)
            assert not f.read().strip()
        depths,states=dd,nxt
        print(n,3**n,counts['certified'],counts['ties'],counts['errors'], flush=True)
        sums.update(counts)
    print(sums,misses)


if __name__=='__main__':
    replay(sys.argv[1])
