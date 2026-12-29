"""Expand the terminal functional including a possible final division."""
from words import *
from collections import Counter
from runpy import run_path
lib=run_path('../cost33/forms.py')
row=lib['row']
def transport(w,s,d):
    u=tuple(int(c)*s%3 for c in w)
    l=3-u[0]
    path=()
    if d:
        assert d==1
        _,seq=lib['descend'](w,s,1)
        assert seq[1][2]==0 and seq[0][4]==1
        path=(seq[0],)
    stages=tuple((*u[i:i+2],row(u[:i+2])[1][0]) for i in range(15,45,2))
    def route(i):
        return lib['cached'](stages[i:],0,l,2-d,d,path)
    return u,stages,route

def tied(w,s,k,d):
    u,stages,route=transport(w,s,d)
    h=0
    while 729*3**h<k:h+=1
    assert 729*3**h==k
    x,y=route(0)
    assert x.first()>h and y.first()==h
    assert ((1+u[14]*row(u[:15])[1][0])*x.x[h+1]+y.x[h])%3==0
    tags=[]
    for i in range(1,16):
        for side,f in enumerate(route(i)):
            cut=729*3**(i-1+side+f.first())
            assert cut>=k
            if cut==k:tags.append((i,side,f.x[f.first()]))
    return x.trits(),y.trits(),h,None,tuple(tags)

if __name__=='__main__':
    hist=Counter()
    for w,s,k,d,g in flagged():
        x,y,h,_,tags=tied(w,s,k,d)
        hist[d,h,tuple(t[:2] for t in tags)]+=1
    for key,n in sorted(hist.items()):print(*key,n)
