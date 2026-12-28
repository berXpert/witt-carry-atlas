"""Multiplicity of affine polynomial actions, including translations."""
from collections import Counter
from math import log2
from itertools import product

def actions(l,z,n):
    # At step i the three basis coordinates are packed n+1 places apart.
    k = 3*(n+1)
    def walk(x,y,b,r,w):
        if not r:
            yield (x,y), w
            return
        for p in (1,2):
            v = (b-p)%3
            t = tuple((c+p*l*a+p*(i==2*(n+1)))%3
                      for i,(a,c) in enumerate(zip(x,y)))
            for q in (1,2):
                u = (x[0],)+tuple((x[i+1]+p*l*x[i]+q*v*(t[i]+v*(i==2*(n+1))))%3
                                  for i in range(k-1))
                yield from walk(u,t,v,r-1,w+str(p)+str(q if v else 0))
    return walk(tuple(int(i==0) for i in range(k)),
                tuple(int(i==n+1) for i in range(k)),z,n,'')


if __name__=='__main__':
    for n in range(1,9):
        for l in (1,2):
            loss=0
            weight=1
            witness=None
            for z in range(3):
                counts=Counter()
                ends={}
                first={}
                for a,w in actions(l,z,n):
                    counts[a]+=1
                    ends[a]=(z-sum(map(int,w[::2])))%3
                    if first.setdefault(a,w)!=w:
                        witness=(z,first[a],w)
                if n==8:
                    hist=Counter(counts.values())
                    row=tuple(Counter(ends.values())[j] for j in range(3))
                    assert row==[(2791,4530,4530),(2339,3910,3487),(2339,3487,3910)][z]
                    for c,k in hist.items():
                        weight *= c**(c*k)
                    print(l,z,row,sorted(hist.items()))
                loss+=sum(c*log2(c) for c in counts.values())/(3*4**n)
            if n==8:
                # log2(weight) > (2-1.62735) * 8 * 3 * 4^8
                assert (weight.bit_length()-1)*100000 > 37265*8*3*4**8
            print(n,l,round(2-loss/n,8),witness)
