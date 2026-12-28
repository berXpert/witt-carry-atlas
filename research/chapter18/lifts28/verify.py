"""Exhaust nonlinear tangent jets through h=6 for all actual orbit differences."""
from classify import A,P,Q,lin,vec,step,Path
from itertools import product


def tangent(u,c):
    for h,a in enumerate(c,1):
        if a:u=step(bytes(81)+u,324,h,a)[81:]
    return u


def main():
    rows=Path(__file__).with_name('expected.txt').read_text().splitlines()
    differences={}
    for line in rows:
        t=line.split()
        if t[0] in ('single','distinct'):break
        if len(t[0])==7:
            key=t[0],t[-1]
            differences[key]=set()
            seen=[]
        else:
            V=[bytes(map(int,a)) for a in t[2:]]
            for x in V:
                for y in seen:
                    d=lin((1,x),(-1,y))
                    assert all(not a or (405+i)%3==0 and (i==0 or i>=6)
                               for i,a in enumerate(d))
                    differences[key].add(d)
            seen.extend(V)
    assert len(differences)==24
    T=set()
    U={s:set() for s in (1,2)}
    for c in product(range(3),repeat=6):
        T.add(tangent(vec(e411=1),c))
        assert tangent(P,c)==lin((1,P),(c[0],Q))
        assert tangent(Q,c)==Q
        for (sig,m),ds in differences.items():
            mixed=sig in ('1110000','2110000')
            for d in ds:
                a=tangent(d,c)
                for v in (a,bytes(x*(-1)**(405+i)%3 for i,x in enumerate(a))):
                    assert v[0] or v[9] or v[18]
                    if mixed:
                        assert v[9] or v[18]
                        U[int(sig[0])].add(v)
                    else:
                        assert v[0] or v[9]
                    if sig!='1112200':
                        for s in ((int(sig[0]),) if mixed else (1,2)):
                            assert v[9] or (v[0]+s*v[18])%3
    assert len(T)==729
    plane={lin((b,P),(d,Q)) for b,d in product(range(3),repeat=2) if b or d}
    assert all(plane<=D for D in U.values())
    space={lin((a,A),(b,P),(d,Q)) for a,b,d in product(range(3),repeat=3) if a or b or d}
    assert space==U[1]|U[2]|{A,lin((-1,A))}
    print('24 classes, 729 tangent jets, both signs, all 26 nonzero vectors covered')


if __name__=='__main__':
    main()
