"""Boundary coefficients, order fibers and subtree controls."""
from pathlib import Path
from runpy import run_path
from itertools import product
from collections import Counter
import sys

T=run_path(str(Path(__file__).resolve().parents[1]/'transfer'/'check.py'))
rows,neg,square,order,limit=(T[k] for k in ('rows','neg','square','order','limit'))
V='1221122'
W=V+'11'
LEFT=['1112121','1122121']
RIGHT=['1112222','1122222']


def verify(w,r,m,delta):
    c=3-int(w[-1])
    cap=24*r
    def pair(s):
        _,a,b=next(rows(len(s),cap,{s}))
        return [list(v)+[0]*(cap-len(v)) for v in (a,b)]
    def add(a,b):
        return [(x+y)%3 for x,y in zip(a,b)]
    def mul(a,b):
        return [(x+y-z)%3 for x,y,z in zip(square(a,cap),square(b,cap),square(add(a,b),cap))]
    def cube(a):
        return [a[i//3] if i%3==0 else 0 for i in range(cap)]
    def norm(a):
        return [c*i%3 for i in a]
    z,v=w[:-1],w[:-2]
    u,_=pair(v)
    x,y=pair(z)
    h,j=pair(z+'0')
    a,b=pair(w)
    assert [order(t) for t in (u,x,y,a,b)]==[r,2*r,3*r,3*r,6*r]
    assert y[:4*r]==cube(u)[:4*r]
    assert add(j,mul(mul(x,y),h))[:10*r]==add(cube(x),cube(y))[:10*r]
    L=[limit(z,1),limit(v,3)]
    assert L[0]>=18*r and L[1]>=30*r
    E=norm(add(b,norm(square(a,cap))))
    assert order(E)==m
    X,Y=norm(x),norm(y)
    if delta is not None:
        assert 2*m==15*r
        H=add(square(E,cap),mul(square(cube(X),cap),Y))
        assert order(H)==15*r+delta
        d=m+order(H)
        child=pair(w+str(c)*3)[0]
        assert order(child)==d
        assert c*child[d]%3==E[m]*H[order(H)]%3
        print(w,r,m,L,Y[3*r],delta,d)
    else:
        assert 15*r<2*m<18*r
        print(w,r,m,L,'strict')


def census(folder):
    for n in range(7,14):
        with (folder/f'atlas{n}').open() as f:
            R=[tuple(map(int,line.split())) for line in f]
        assert len(R)==3**n
        def state(w):return R[int(w,3)]
        if n==7:
            controls=[]
            for i,(d,e,p,q) in enumerate(R):
                if (d,e,sorted((p,q)))!=(54,108,[108,135]):continue
                w=''; j=i
                for _ in range(7):
                    w=str(j%3)+w
                    j//=3
                if w<neg(w):controls.append((w,'1' if p<q else '2'))
            assert len(controls)==9
        if n==9:
            exits=Counter()
            for w,c in controls:
                s=w+c+c
                m=max(state(s)[2:])
                M=max(state(neg(s))[2:])
                exits[m,M]+=1
                assert (m!=M)==(w==V)
            assert exits=={(405,405):4,(411,411):2,(407,407):2,(411,407):1}
            print(exits)
            # Even sorting the pair of delayed orders loses no uniqueness.
            assert sum(1 for _,_,p,q in R if sorted((p,q))==[324,407])>=1
            candidates={i for i,(_,_,p,q) in enumerate(R) if sorted((p,q)) in ([324,407],[324,411])}
            def negative(i):
                j=0
                for k in range(9):
                    j+=(-i%3)*3**k
                    i//=3
                return j
            matches={i for i in candidates if negative(i) in candidates
                     and max(R[i][2:])!=max(R[negative(i)][2:])}
            assert matches=={int(W,3),int(neg(W),3)}
        for side,peers in [(False,LEFT),(True,RIGHT)]:
            for peer in peers:
                root,alt=(neg(V),neg(peer)) if side else (V,peer)
                exceptions=[]
                for s in map(''.join,product('012',repeat=n-7)):
                    if state(root+s)!=state(alt+s):exceptions.append(s)
                assert exceptions==(['201200'] if n==13 and not side else [])
                if exceptions:
                    assert state(root+'201200')==(486,2490,972,972)
                    assert state(alt+'201200')==(486,2484,972,972)
    print('subtree checks passed')


if __name__=='__main__':
    for w,r,m,M,a,b in [('12211',6,45,45,0,0),(V,18,135,135,6,2),
                        (W,54,411,407,None,None)]:
        verify(w,r,m,a)
        verify(neg(w),r,M,b)
    if len(sys.argv)>1:census(Path(sys.argv[1]))
