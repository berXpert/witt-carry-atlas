"""Python 3.9+, standard library. Run directly, with assertions enabled."""
from collections import Counter
from hashlib import sha1
from itertools import product, combinations_with_replacement
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Enable assertions")
def source(name, digest):
    data = (ROOT/name).read_bytes()
    assert sha1(b"blob %d\0"%len(data)+data).hexdigest() == digest
    return data.decode().splitlines()

P = dict(row.split() for row in source("../protection/projection.tsv","617d5ec25dbebdb0380d1eb7cd4c1a0e66a71c9a"))
assert len(P)==80 and len(set(P.values()))==38
assert all(len(s)==4 and set(s)<=set("012") for s in P.values())
def point(s): return tuple(map(int,s))
def gap(s):
    x,y=map(int,s.split(","))
    return abs(x-y)
rows=[]
for row in source("../twelve/witnesses.tsv","776cd542f966c9dd7ee15924eb90f340b4292a1f")[1:]:
    i,j,l,r,d=row.split()
    assert {gap(l),gap(r)}=={0,162}
    delta=dict(tuple(map(int,v.split(":"))) for v in d.split(","))
    assert len(delta)==len(d.split(",")) and set(delta.values())<={1,2}
    x,y=point(P[i]),point(P[j])
    assert tuple((s-t)%3 for s,t in zip(x,y))==tuple(delta.get(k,0) for k in (972,984,988,990))
    rows.append((i,j,x,y,len(delta)))
assert Counter(w for i,j,x,y,w in rows)=={1:16,2:21,3:41}
assert len({(i,j) for i,j,*_ in rows})==78 and set(P)=={z for i,j,*_ in rows for z in [i,j]}
points=list(product(range(3),repeat=4))

def expanded(a,b,c,d):
    return a-b+d+c*c+d*d,a+d+a*d+b*b-b*d+c*c+d*d,a+b+d+a*d+b*d+c*c+d*d
def common(a,b,c,d,t):
    u=(a+b)*d
    v=b*(b+d)
    z=a+b+d+u+t
    return a-b+d+t,z-b+v,z
def fixed(a,b,c,d): return common(a,b,c,d,c*c+d*d)
def flipped(a,b,c,d): return common(a,b,c,d,(d-c)*(d+c))
def cubic(a,b,c,d):
    g=d*(a+b+d)
    h=(a-b+d)*(g-a-b)
    return a+b+c+d+g,c+d+h,c-b+g+h
def quartic(a,b,c,d):
    g=(a-b)*(a+b-c)
    h=(g+a+b+d)*(g-a-d)
    return a+b+c+d,h+g-a+d,h+g-a+b+d
schedules=[fixed,flipped,cubic,quartic]
def val(f,x):return tuple(t%3 for t in f(*x))
def hit(f,x,y):return ''.join('1' if a!=b else '0' for a,b in zip(val(f,x),val(f,y)))
def validate():
    for x in points:
        assert val(fixed,x)==val(expanded,x)
        assert val(flipped,x)==tuple((z+x[2]**2)%3 for z in val(expanded,x))
    out=["first\tsecond\tx\ty\tdistance\tfixed\tflipped\tcubic\tquartic"]
    for i,j,x,y,w in rows:
        flags=[hit(f,x,y) for f in schedules]
        for bits in flags:
            for r in range(1,4):
                assert w+bits[:r].count('1')>r
            assert bits.count('0')<w
        out.append('\t'.join([i,j,P[i],P[j],str(w)]+flags))
    for f in schedules:
        print(f.__name__,[dict(sorted(Counter(hit(f,x,y).count('1') for _,_,x,y,w in rows if w==d).items())) for d in (1,2,3)])
    assert Counter(w for _,_,x,y,w in rows if (x[2]**2-y[2]**2)%3)=={1:2,3:17}
    return '\n'.join(out)+'\n'

def dot(x,y): return sum(a*b for a,b in zip(x,y))%3
def dirs(n):
    return [x for x in product(range(3),repeat=n) if next((a for a in x if a),0)==1]
def gates01():
    # Independent of both C++ and the quadratic census. Derive missing
    # row sets using plain field evaluation with first-nonzero normalization.
    lin={u:tuple(dot(u,x) for x in points) for u in product(range(3),repeat=4)}
    D=dirs(4)
    endpoints=[(points.index(x),points.index(y),w) for _,_,x,y,w in rows]
    m2=sum(1<<k for k,(_,_,w) in enumerate(endpoints) if w==2)
    def eligible(seq):
        for table in seq:
            mask=0
            for k,(i,j,w) in enumerate(endpoints):
                if table[i]==table[j]:
                    if w==1:break
                    mask |= 1<<k
            else: yield mask
    def stats(masks):
        pair=0
        for i,j in combinations_with_replacement(range(len(masks)),2):
            a,b=masks[i],masks[j]
            if a&b&m2:continue
            pair=1
            for c in masks[j:]:
                assert (c&(a|b)&m2) or (c&a&b), "valid <=1 gate triple"
        return pair
    simple=list(eligible(lin[x] for x in D))
    assert len(simple)==8 and stats(simple)==0
    cases=pairs=outputs=0
    for u,v in combinations_with_replacement(D,2):
        g=[a*b%3 for a,b in zip(lin[u],lin[v])]
        checks=simple+list(eligible(tuple((a+b)%3 for a,b in zip(g,L)) for L in lin.values()))
        cases+=1
        pairs+=stats(checks)
        outputs+=len(checks)
    assert (cases,pairs,outputs)==(820,15,7167)
    print('0/1 products: no valid triple. First-gate cases, pair successes, eligible outputs:',cases,pairs,outputs)

def coeff(i):return tuple(i//(3**k)%3 for k in range(6))
def reduced_degree(values):
    # Interpolate each variable at 0,1,2, in lexicographic grid order.
    v=list(values)
    for stride in (1,3,9,27):
        for i in range(81):
            if (i//stride)%3:continue
            j,k=i+stride,i+2*stride
            a,b,c=v[i],v[j],v[k]
            v[j]=(c-b)%3
            v[k]=(-a-b-c)%3
    return max(sum(x) for x,w in zip(points,v) if w)
def check_winners():
    records=[tuple(map(int,l.split())) for l in (ROOT/'winners.tsv').read_text().splitlines()]
    assert len(set(records))==len(records)==906
    counts=Counter()
    configurations=set()
    found=set()
    for rec in records:
        i,j,u,v,*out=rec
        assert 0<i<=j<81 and 0<u<=v<162 and max(out)<486
        l,m,s,t,*H=map(coeff,rec)
        def evaluate(x):
            z=x+(dot(l,x)*dot(m,x)%3,)
            z+=(dot(s,z)*dot(t,z)%3,)
            return tuple(dot(h,z) for h in H)
        values={x:evaluate(x) for x in points}
        for _,_,x,y,w in rows:
            assert sum(a==b for a,b in zip(values[x],values[y]))<w
        deg=max(map(reduced_degree,zip(*values.values())))
        assert deg==(3 if u<81 else 4)
        assert out[1]>=243
        counts[deg]+=1
        counts['sum']+=40 in out
        if 40 in out:assert deg==4
        configurations.add((deg,i,j,u,v))
        for f in (cubic,quartic):
            if all(val(f,x)==values[x] for x in points):found.add(f.__name__)
    assert found=={'cubic','quartic'}
    assert counts=={3:140,4:766,'sum':103}
    assert Counter(t[0] for t in configurations)=={3:69,4:165}
    print('Two-product records replayed:',dict(counts),'in',len(configurations),'gate configurations')
if __name__=='__main__':
    assert validate()==(ROOT/'hits.tsv').read_text()
    gates01()
    check_winners()
    print('PASS')
