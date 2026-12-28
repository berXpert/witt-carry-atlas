import sys
sys.path.insert(0,'../blocks')
from predict import slots, words, advance

if not __debug__:
    raise RuntimeError("enable assertions")


def rows(A,B):
    x,s = A[0],B[0]
    assert x*s
    e = [(x*a+s*b)%3 for a,b in zip(A,B)]
    e[0]=0
    c = [1]+[(s*b-x*a)%3 for a,b in zip(A[1:],B[1:])]
    for i in range(1,len(A)):
        c[i-1] = (c[i-1]+s*x*e[i])%3
    # Rebuild from Q_(j-1) below 5M-1 and the full negative graph.
    assert not B[-1]
    recovered = [0,x*s*(c[0]-1)%3,*e[2:-1],-c[-1]%3]
    assert recovered==e
    for i in range(1,len(A)):
        u = (c[i]-s*x*(e[i+1] if i+1<len(A) else 0))%3
        assert (x*(u-e[i]))%3==A[i] and (-s*(u+e[i]))%3==B[i]
    return tuple(c),tuple(e)


def depth(c):
    return next((i for i,v in enumerate(c) if v),None)


def test(j):
    seen = [{} for _ in range(j+1)]
    fail = {}
    for w in words(2*j+1):
        A,B = slots(w)
        x,s = A[0],B[0]
        if not s:
            continue
        c,e = rows(A,B)
        kids = tuple(depth(rows(*advance(A,B,3-s,b))[0]) for b in (1,2))
        for k in range(j+1):
            if k in fail:
                continue
            v,y = seen[k].setdefault((x,s,c,e[len(e)-k:-1]),(w,kids))
            if kids!=y:
                fail[k]=(v,w,y,kids,c,e)
    first = min(set(range(j+1))-fail.keys())
    assert first==(0 if j<5 else j-1)
    print('level',j,'first working layer',first,'witness',fail.get(j-2))


def witness(v,w,pair):
    from scan import ghosts,graph
    j = len(v)//2
    seen = []
    for word in (v,w):
        A,B = slots(word)
        c,e = rows(A,B)
        k = rows(*slots(word+pair))[0]
        print(word,A[0],B[0],c,e,pair,k)
        seen.append((A[0],B[0],c,e,k))
        for r in (word,word+pair):
            m = 3**(len(r)//2)
            _,a,b = next(ghosts([r],6*m-1))
            x,s,d,_,_,H = graph(a[2*m:],b[4*m:],m)
            C,E = rows(*slots(r))
            assert {i:x*s*t%3 for i,t in enumerate(H[:m]) if t}=={
                m-m//3**i:t for i,t in enumerate(C) if t}
            assert d==15*m-m//3**depth(C)
        for n in (1,2,10):
            p = word[0]+'2211'*n+word[1:]
            def pad(row):
                return row+(0,)*(2*n)
            assert rows(*slots(p))==(pad(c),pad(e))
            assert rows(*slots(p+pair))[0]==pad(k)
    a,b = seen
    assert a[:3]==b[:3]
    assert [i for i,(u,t) in enumerate(zip(a[3],b[3])) if u!=t]==[2]
    assert depth(a[4])!=depth(b[4])


if __name__=='__main__':
    for j in range(2,7):
        test(j)
    witness('11122221122','12112112221','12')
    witness('1211211222112','1221121211111','22')
