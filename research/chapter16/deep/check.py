"""Horizon seeds and exact widths for the deep zero-free cases."""
import sys
from collections import Counter
from pathlib import Path

root=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(root/'horizon'),str(root/'states')]
import seeds as H
from bench import panel
from wide import wide
from refine import unresolved

def edit(w):
    c=w[-1]
    return w[:-1]+H.neg(c)+c+H.neg(c)

def certify(w):
    z,c=w[:-1],int(w[-1])
    r=2*3**((len(w)-3)//2)
    H.r,H.N=r,10*r
    m,n=H.seed(z,c),H.seed(H.neg(z),3-c)
    for i in range(1,len(z)+1):
        def edge(v):
            x,y=H.pair(v)
            return tuple(H.order(H.plus(y,H.scale(H.sq(x),-s))) for s in (1,2))
        assert edge(z[:i])==edge(H.neg(z[:i]))[::-1]
    assert 15*r<2*min(m,n)<16*r and m!=n
    return r,m,n

def main():
    words={s.split()[0] for s in (root/'cover/frozen.txt').read_text().splitlines()
           if '0' not in s.split()[0]}
    assert len(words)==208
    bases={}
    for v in words:
        u=v
        while len(u)>9 and u[-1]==u[-3]!=u[-2]:
            u=u[:-3]+u[-2]
        if len(u)<=11:
            bases[v]=u
    assert len(bases)==10
    predictions={}
    for v,u in sorted(bases.items()):
        r,m,n=certify(u)
        first=min(j for j in range(1,20,2) if 3**(j//2)>min(m,n)-15*r//2)
        x=u
        while x!=v:
            assert len(x)<17
            x=edit(x)
            m,n=min(3*m,16*r+m),min(3*n,16*r+n)
            r*=3
            first+=2
        predictions[v]=(m,n,first)
        print(u,v,m,n,n-m,first,flush=True)
    assert Counter(j for m,n,j in predictions.values())=={11:2,13:6,15:2}
    t=panel()
    for w,(m,n,first) in predictions.items():
        p,q=(26244,m) if w[-1]=='1' else (m,26244)
        P,Q=(n,26244) if w[-1]=='1' else (26244,n)
        assert t[w][2:]==(p,q) and t[H.neg(w)][2:]==(P,Q)
    for j in (7,9,11):
        t=unresolved(t,dict(wide(t,j)),j+2)
    assert {w for w in t if w[0]=='1'}=={w for w,(_,_,j) in predictions.items() if j>11}
    print('All eight unresolved representatives match exactly.')

if __name__=='__main__':
    main()
