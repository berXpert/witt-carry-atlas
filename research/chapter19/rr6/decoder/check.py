"""RR6. Raw jet certificates and decision lower bounds on 56 silent histories."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from itertools import combinations, product
from math import comb
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

OFF = (-2187,-729,-243,-81,-27,*range(0,28,3))
ROWS = Path(__file__).resolve().parents[2]/'rr5/ghost/rows.txt'


def parent(line):
    w,x,s,p,h,c = line.split()
    raw = check_output([sys.argv[1]],input=f'{w} 10962 2\n',text=True)
    a,b = [list(map(int,v)) for v in raw.split()]
    assert len(a)==len(b)==10963
    return w,int(x),int(s),int(h),int(c),a,b


def jet(z,origin):
    assert all(not v or i-origin in OFF for i,v in enumerate(z[:origin+28]))
    return tuple(z[origin+i] for i in OFF)


def decode(U,V):
    # No supplied labels. Classify using two coefficients before the origins.
    x,s = U[2],V[4]
    if not s:
        return (32808 if x else 32814),1,1
    if U[5]:
        return 32805,-x%3,s*U[5]%3
    d = (V[-1]-s*x*U[-1])%3
    if d:
        return 32832,x*d%3,x*d%3
    return 32856,-x*s%3,-x*s%3


def certify(a,b,x,s,h,c):
    assert (a[0],b[0])==(x,s)
    if h==32814:
        assert x==s and a[:5]==(x,0,0,x,0) and b[:5]==(x,3-x,x,x,0)
        assert b[5]==0 and c==1
    elif h==32808:
        assert x==s and a[:5]==(x,3-x,x,0,0) and b[:5]==(x,0,x,0,0)
        assert b[5]==0 and c==1
    else:
        assert a[:5]==(x,0,x,0,x) and b[:5]==(s,3-x,0,x,s)
        if h==32805:
            assert a[5]==-s*x%3 and b[5]==1 and c==3-x
        else:
            assert not any(a[5:-1]+b[5:-1])
            d=(b[-1]-s*x*a[-1])%3
            assert (h,c)==((32832,x*d%3) if d else (32856,-x*s%3))
    assert decode(a,b)==(h,c,c)


@lru_cache(None)
def columns(origin,e,l,m,n):
    # f=e t (1+l t+m t^2+n t^8). The effective shifts are multiples
    # of the largest power of 3 dividing the original degree.
    cols=[]
    for j in OFF:
        r=origin+j
        d=3
        while r%(3*d)==0:
            d*=3
        k=(27-j)//d
        assert k<=9
        p=[1]+[0]*k
        for _ in range((r//d)%27):  # (1+O(t))^27=1 mod t^10
            p=[(v+(l*p[i-1] if i else 0)+(m*p[i-2] if i>=2 else 0)+
                (n*p[i-8] if i>=8 else 0))%3 for i,v in enumerate(p)]
        sign=e if r%2 else 1
        cols.append(tuple(sign*p[(i-j)//d]%3 if i>=j and (i-j)%d==0 else 0 for i in OFF))
    return tuple(zip(*cols))


def move(z,origin,params):
    return tuple(sum(i*j for i,j in zip(row,z))%3 for row in columns(origin,*params))


def lower(inputs,adaptive,fixed):
    # Each plausible adaptive tree must also work on this finite sample.
    # Queries outside these thirty coordinates vanish throughout the sample.
    rows = sorted(inputs)
    full=(1<<len(rows))-1
    groups=tuple(sum(1<<i for i,(_,h) in enumerate(rows) if h==y)
                 for y in sorted({h for _,h in rows}))
    tests=[]
    for j in range(30):
        parts=tuple(sum(1<<i for i,(q,_) in enumerate(rows) if q[j]==u) for u in range(3))
        if full not in parts:
            tests.append(parts)

    @lru_cache(None)
    def possible(mask,d):
        count=sum(bool(g&mask) for g in groups)
        if count<=1:
            return True
        if count>3**d:
            return False
        return any(all(possible(mask&p,d-1) for p in parts)
                   for parts in tests if all(mask&p!=mask for p in parts))

    assert not possible(full,adaptive-1)
    assert possible(full,adaptive)
    if fixed>adaptive:
        assert fixed==adaptive+1
        for js in combinations(range(30),fixed-1):
            mapping={}
            for q,h in rows:
                key=tuple(q[j] for j in js)
                if mapping.setdefault(key,h)!=h:
                    break
            else:
                raise AssertionError(js)
    print(len(rows),'sample jets, adaptive >=',adaptive,'fixed >=',fixed)


def failed(a):
    # [t^6723] A(t(1+t^7)), with no modular shortcut.
    return sum(v*comb(i,(6723-i)//7) for i,v in enumerate(a[:6724])
               if v and (6723-i)%7==0)%3


def main():
    lines=[line for line in ROWS.read_text().splitlines() if int(line.split()[4])>=32805]
    assert len(lines)==56
    sample=set()
    counts=Counter()
    with ThreadPoolExecutor(6) as pool:
        for w,x,s,h,c,A,B in pool.map(parent,lines):
            a,b=jet(A,6561),jet(B,10935)
            certify(a,b,x,s,h,c)
            if w in ('212111212222122','212112121111122'):
                print('RR5 witness',w,h,c,A[6561],A[6723],failed(A))
                assert A[6561]==0
                if h==32856:
                    assert A[6723]==2 and failed(A)==1
                else:
                    assert h==32832 and A[6723]==1
            counts[x,s,h,c]+=1
            for params in product((1,2),range(3),range(3),range(3)):
                e=params[0]
                u,v=move(a,6561,params),move(b,10935,params)
                assert u[:5]==a[:5] and v[:5]==b[:5]
                assert v[5]==(e if h==32805 else 0)
                assert decode(u,v)==(h,c,c*(e if h%2 else 1)%3)
                y=(u[1]+u[3])%3
                q=(v[5]+y)%3
                assert bool(q)==(h in (32805,32808,32814))
                if q:
                    assert h=={0:32805,x:32814,3-x:32808}[y]
                    if h==32805:
                        assert e==q
                sample.add((u+v,h))
    print('verified',sum(counts.values()),'parents and 54 substitutions each')
    for key,count in sorted(counts.items()):
        print(*key,count)
    for x,s in product((1,2),repeat=2):
        print('mixed',x,s)
        lower({(q,h) for q,h in sample if q[0]==x and q[15]==s and q[4]},3,3)
        if x==s:
            print('all with supplied signs',x,s)
            lower({(q,h) for q,h in sample if q[0]==x and q[15]==s},4,5)
    print('all without labels')
    lower(sample,5,5)


if __name__=='__main__':
    main()
