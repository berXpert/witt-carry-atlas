"""RR26: small-chart lower bounds and a direct check of the full witness."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or (__name__=='__main__' and len(sys.argv)!=3):
    raise SystemExit('usage: python3 -B check.py 51.txt witness.txt')

# Use only the low-level bit-pair field primitives.
ops = run_path(str(Path(__file__).resolve().parents[2]/'rr21/review/check.py'))
pack, multiply, insert = (ops[k] for k in ('pack','product','insert'))


def load(path, size):
    pts = [tuple(map(int,s)) for s in Path(path).read_text().splitlines()]
    assert len(pts)==len(set(pts))==size
    assert all(len(p)==46 and set(p)<={0,1,2} for p in pts)
    return sorted(pts)


def small_chart(p):
    x,s,w = p[0],p[23],p[28]
    if not p[2]:
        return 'T'
    if not w:
        return 'M'
    return 'E' if x==s else 'O'


def restrictions(p):
    # Restrict the grid ideal to p. Every residual point has V6=0.
    u,v = p[:23],p[23:]
    x = u[0]
    assert x in (1,2) and v[7]==0
    out = [u[1]+x,u[2]-x,u[3],u[4],v[0]-x,v[1],v[2]-x,v[3],v[4],v[5],v[6]+x]
    for i in range(6,23):
        rhs = {8:x,11:-v[7],14:-v[8]-x,17:-v[9],20:-v[10]}.get(i,0)
        out.append(u[i]+v[i]-rhs)
    out.append(u[5]**2-1)
    return [c%3 for c in out]


def filtration(pts,limit=10):
    # Earlier sites occupy low bits. K starts with linear grid equations,
    # plus one quadratic at degree two. Products grow one degree at a time.
    linear,C,K = {},{},{}
    for col in zip(*reversed(pts)):
        insert(linear,pack(col))
    *forms,quad = map(pack,zip(*map(restrictions,reversed(pts))))
    levels = [[insert(C,((1<<len(pts))-1,0))],[]]
    yield C.copy(),K.copy()
    for d in range(1,limit+1):
        for j,basis in enumerate((C,K)):
            additions = [t for u in levels[j] for v in linear.values()
                         if (t:=insert(basis,multiply(v,u)))]
            if j and d<=2:
                for row in forms if d==1 else [quad]:
                    if (t:=insert(K,row)):
                        additions.append(t)
            levels[j] = additions
        assert all(not insert(C,k) for k in K.values())
        yield C.copy(),K.copy()


def dot(a,b,c,d):
    return (bin((a&c)|(b&d)).count('1')-bin((a&d)|(b&c)).count('1'))%3


def orthogonal(rows,n):
    # Solve the triangular annihilation equations on the first n sites.
    pivots = sorted(i for i in rows if i<n)
    for j in range(n):
        if j in rows:
            continue
        a,b = 1<<j,0
        for i in pivots:
            z = dot(a,b,*rows[i])
            if z==1:
                b |= 1<<i
            if z==2:
                a |= 1<<i
        assert all(not dot(a,b,*rows[i]) for i in pivots)
        yield a,b


def plus(v,w):
    a,b = v
    c,d = w
    return (a&~(c|d))|(c&~(a|b))|(b&d), (b&~(c|d))|(d&~(a|b))|(a&c)


def supports(C,K,n):
    # Here the local obstruction quotient has dimension one.
    Cdual,Kdual = (list(orthogonal(B,n)) for B in (C,K))
    assert len(Kdual)==len(Cdual)+1
    u = next(t for t in Kdual if any(dot(*t,*v) for i,v in C.items() if i<n))
    words = [u]
    for v in Cdual:
        words += [plus(t,w) for t in words for w in (v,v[::-1])]
    assert len(set(words))==3**len(Cdual)
    masks = {a|b for a,b in words}
    print('sites, local ranks C K, representatives, distinct supports',
          n,n-len(Cdual),n-len(Kdual),len(words),len(masks))
    print('support sizes',sorted(Counter(map(weight,masks)).items()))
    return masks


def weight(mask):
    return bin(mask).count('1')


def defect(pair,n,mask):
    # Rest of R is always retained. Test the surviving local quotient.
    def local_loss(B):
        restricted = {}
        nrows = 0
        for i,(a,b) in B.items():
            if i<n:
                nrows += 1
                insert(restricted,(a&mask,b&mask))
        return nrows-len(restricted)
    C,K = pair
    return local_loss(C)-local_loss(K)


def select(pts,fn):
    return sum(1<<i for i,p in enumerate(pts) if fn(p))


def complete(pts,base,k):
    free = [1<<i for i in range(len(pts)) if not base>>i&1]
    for extra in combinations(free,k):
        yield base+sum(extra)


def passes(table,n,mask):
    return all(defect(pair,n,mask)==0 for pair in table)


if __name__=='__main__':
    R,W = load(sys.argv[1],720), load(sys.argv[2],192)
    assert set(W)<=set(R)
    profile = [1,8,19,29,36,35,26,14,5,1,0]
    groups = {name:[p for p in R if small_chart(p)==name] for name in 'EMOT'}
    E,M = groups['E'],groups['M']
    big = groups['O']+groups['T']
    assert list(map(len,(E,M,big)))==[24,48,648]

    table = list(filtration(E+M+big))
    assert [len(C)-len(K) for C,K in table]==profile
    assert len(table[-1][1])==720
    masks = supports(*table[3],24)
    assert min(map(weight,masks))==8
    e8 = {f for f in masks if weight(f)==8}
    assert e8=={select(E,lambda p:(2*p[14]-p[37]-c*p[0])%3==0) for c in range(3)}

    tabM = list(filtration(M+E+big,4))
    masks = supports(*tabM[4],48)
    base = select(M,lambda p:p[0]!=p[23] and (p[37]+p[14]+p[45])%3==0)
    assert weight(base)==12 and {f for f in masks if weight(f)<=14}=={base}
    for k in range(3):
        choices = list(complete(M,base,k))
        valid = [f for f in choices if passes(tabM,48,f)]
        assert k==2 or not valid
        print('M size, candidates, survivors',12+k,len(choices),len(valid))
    m14 = set(valid)
    assert m14=={base | (1<<i) | (1<<M.index(tuple(-x%3 for x in p)))
                 for i,p in enumerate(M) if p[0]==p[23]}
    assert len(m14)==12 and len(e8)==3
    assert all(passes(table,72,e|(m<<24)) for e in e8 for m in m14)
    print('joint E8, M14 choices with both large charts retained',len(e8)*len(m14))

    witness = list(filtration(W))
    assert [len(C)-len(K) for C,K in witness]==profile
    assert len(witness[-1][1])==len(W)
    selected = set(W)
    assert select(E,lambda p:p in selected) in e8 and select(M,lambda p:p in selected) in m14
    print('witness partition',sorted(Counter(map(small_chart,W)).items()))
    print('witness residual ranks',*[len(C) for C,K in witness])
    print('witness grid-vanishing ranks',*[len(K) for C,K in witness])
    print('common compatibility costs',*profile)
