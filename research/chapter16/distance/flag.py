"""Compare full optimization to a single nested family of monomial spans."""
from witness import packed
from pathlib import Path
from math import log2
import numpy as np
for line in Path(__file__).with_name('frontier.txt').read_text().splitlines():
    if line.startswith('bits,'):
        m=int(line.split()[-3])
        s=(m+1)//2
        n=2**(m-1-s)
        W=np.array([list(r) for r in packed(m-1)],dtype=np.uint8)
        # Sample order has first digit most significant. Reorder the
        # monomial axes after the subset Mobius transform.
        for i in range(m-1):
            T=W.reshape(-1,2,2**i,W.shape[1])
            T[:,1]^=T[:,0]
        W=W.reshape(*([2]*(m-1)),-1).transpose(*reversed(range(m-1)),m-1).reshape(n,-1,W.shape[1])
        active=W.any(axis=1)
        for a in range(2**(m-1)):
            loss=1 if not a else 1+2*a-a.bit_count()+m-(a&-a).bit_length()
            d=2**m-loss
            assert np.flatnonzero(active[:,d])[-1]==a>>s
        h=0
    if line.startswith('excluded'):
        h+=1
        missing=set(map(int,line.split()[1:]))
        expected=set(np.flatnonzero(active[h:].any(axis=0)))
        print(m,h,len(expected),len(missing^expected))
