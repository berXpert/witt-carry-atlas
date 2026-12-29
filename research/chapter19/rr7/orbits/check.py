"""RR7. Full jets through A+546 and B+26 on the 56 silent histories."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from math import comb
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError('enable assertions')

ROWS = Path(__file__).resolve().parents[2]/'rr5/ghost/rows.txt'
A, B = 6561, 10935


def parent(line):
    w,x,s,p,h,c = line.split()
    raw = check_output([sys.argv[1]],input=f'{w} {B+26} 2\n',text=True)
    a,b = [list(map(int,row)) for row in raw.split()]
    assert len(a)==len(b)==B+27 and (a[4374],b[8748])==(int(x),int(s))
    return w,(int(x),int(s),int(h),int(c),
              {i:v for i,v in enumerate(a[:A+547]) if v},
              {i:v for i,v in enumerate(b) if v})


def through(a,n):
    return {i:v for i,v in a.items() if i<=n and v}


def step(a,k,c,cap):
    """Apply t -> t(1+c t^k) to a sparse jet."""
    out = through(a,cap)
    for i,u in a.items():
        d=1
        while i%(3*d)==0:
            d*=3
        for j in range(1,(cap-i)//(d*k)+1):
            r=i+j*d*k
            out[r]=(out.get(r,0)+u*comb(i//d,j)*pow(c,j,3))%3
    return through(out,cap)


def normalize(a,x,e,l):
    cap=A+225
    p={i:v*pow(e,i,3)%3 for i,v in a.items() if i<=cap}
    p=step(p,1,l,cap)
    for k in range(2,10):
        i=A+27*(k-1)
        p=step(p,k,x*p.get(i,0)%3,cap)
        assert not p.get(i)
    return p.get(cap,0)


def inspect(data):
    counts=Counter()
    for x,s,h,c,a,b in data.values():
        low=through(a,A-1)
        if A-27 not in low:
            assert x==s and c==1
            if A-81 in low:
                assert low=={A-2187:x,A-81:x} and h==32814
            else:
                assert low=={A-2187:x,A-729:3-x,A-243:x} and h==32808
            counts['special']+=1
            continue
        assert low=={A-2187:x,A-243:x,A-27:x}
        if a.get(A):
            assert h==32805 and c==3-x and a[A]==-s*x%3
            assert not any(A<i<A+9 for i in a)
            assert (A+9 in a)==(x!=s)
            counts['odd']+=1
            continue
        assert h in (32832,32856)
        assert b=={B-2187:s,B-729:3-x,B-81:x,B-27:s}
        assert all(i%27==0 for i in a if i<A+153)
        assert a[A+153]==3-x
        assert all(i%9==0 for i in a if i<A+503)
        q=a[A+503]
        ns={normalize(a,x,e,l) for e,l in product((1,2),range(3))}
        assert len(ns)==1
        n=ns.pop()
        want={x:(32856,-x*s%3),3-x:(32832,x*s%3),0:(32832,-s*q%3)}
        assert (h,c)==want[n]
        counts['deep',x*n%3]+=1
    print('special',counts['special'],'odd',counts['odd'],
          'deep by xN', [counts['deep',i] for i in range(3)])


def lower(data):
    # Ordered elementary substitutions on the first history of each pair.
    examples = {
        (1,225): ('2121112122221','2121121211111','000001211'),
        (2,225): ('1212221211111','1212212122221','000001220'),
        (1,503): ('2121212122222','2121221211111','11012000111010201222222111010200222000'),
        (2,503): ('1212121211111','1212112122222','21110111001221100100100111000010110201'),
    }
    for (x,d),(w,v,path) in examples.items():
        for s in (1,2):
            suffix='22' if s==1 else '11'
            x1,s1,h,c,a,b=data[w+suffix]
            x2,s2,h2,c2,a2,b2=data[v+suffix]
            assert (x,s)==(x1,s1)==(x2,s2)
            assert (h!=h2 if d==225 else h==h2 and c!=c2)
            for k,r in enumerate(path,1):
                a=step(a,k,int(r),A+d)
                b=step(b,k,int(r),B+26)
            assert b==b2
            assert a!=through(a2,A+d) and through(a,A+d-1)==through(a2,A+d-1)
            print(x,s,d,'first difference',w+suffix,h,c,v+suffix,h2,c2,path)


def canonical(a,x,e,l,m):
    cap=A+546
    p={i:v*pow(e,i,3)%3 for i,v in a.items()}
    for k in range(1,44):
        if k==1 or k==10:
            p=step(p,k,l if k==1 else m,cap)
            continue
        i=A+min(27*k-27,153+9*k)
        c=p.get(i,0)*x*(1 if k<10 else -1)%3
        p=step(p,k,c,cap)
        assert not p.get(i)
    return tuple(sorted(p.items()))


def orbits(data):
    classes=defaultdict(list)
    for w,(x,s,h,c,a,b) in data.items():
        if h<32832:
            continue
        # At k=44 only offset 503 can shift to 547. Every earlier
        # monomial has slope >1, so this test persists for larger k.
        for i in a:
            if i<A+503:
                r=1
                while i%(3*r)==0:
                    r*=3
                assert r>1 and i+44*r>A+547
        assert (A+503)%3 and a[A+503]
        key=min(canonical(a,x,*v) for v in product((1,2),range(3),range(3)))
        classes[key].append(w)
    assert Counter(map(len,classes.values()))=={1:16,2:8}
    print('deep formal orbits',len(classes),'singletons 16 doubletons 8')
    singles=Counter()
    pairs=Counter()
    for words in classes.values():
        x,s,h,c,a,b=data[words[0]]
        if len(words)==1:
            singles[x]+=1
            continue
        w,v=words
        y,z,g,d,p,q=data[v]
        assert x==y and s!=z and h==g and c!=d
        assert w[:-3]==v[:-3] and (w[-3:],v[-3:])==('122','211')
        assert a==p
        pairs[x]+=1
        print('sign collision',x,w,v,h,'through 546, slope',(A+503)*a[A+503]%3)
    assert singles=={1:8,2:8} and pairs=={1:4,2:4}


lines=[line for line in ROWS.read_text().splitlines() if int(line.split()[4])>=32805]
with ThreadPoolExecutor(6) as pool:
    data=dict(pool.map(parent,lines))
assert len(data)==56
inspect(data)
lower(data)
orbits(data)
