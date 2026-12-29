"""Sharp four-entry bounds by rational simplex, checked by marginal and dual identities."""
from fractions import Fraction as Q
from itertools import combinations, product
from ast import literal_eval
from pathlib import Path
from collections import Counter
import argparse

if not __debug__:
    raise RuntimeError("enable assertions")

X=range(64)
def bits(x):
    return tuple((x>>i)&1 for i in range(6))

def mask(t):
    return sum(1<<i for i,v in enumerate(t) if v)

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def G(x):
    e=bits(x)
    s=sum(e)
    sign=1 if s%2 else -1
    return [sign*(s-1)]+[sign*v for v in e]

def h(x):
    e=bits(x)
    return sum(e[i]*e[5-i] for i in range(3))

def objective(x):
    return 4-4*(h(x)==1)+36*(x==0)

def solve(n,f):
    # Maximize f.(n+Gd), d free as difference of nonnegative vectors.
    c=[dot(f,col) for col in zip(*(G(x) for x in X))]
    table=[]
    for x in X:
        g=G(x)
        table.append(list(map(Q,[-v for v in g]+g+[int(i==x) for i in X]+[n[x]])))
    table.append(list(map(Q,[-v for v in c]+c+[0]*65)))
    basis=list(range(14,78))
    for _ in range(5000):
        j=next((j for j,v in enumerate(table[-1][:-1]) if v<0),None)
        if j is None:
            break
        i=min((r[-1]/r[j],basis[i],i) for i,r in enumerate(table[:-1]) if r[j]>0)[2]
        p=table[i]=[v/table[i][j] for v in table[i]]
        for k,r in enumerate(table):
            if k!=i and r[j]:
                table[k]=[v-r[j]*w for v,w in zip(r,p)]
        basis[i]=j
    else:
        raise RuntimeError("simplex iteration limit")
    y=[Q(0)]*78
    for i,j in enumerate(basis):
        y[j]=table[i][-1]
    d=[a-b for a,b in zip(y[:7],y[7:14])]
    p=[n[x]+dot(G(x),d) for x in X]
    slack=table[-1][14:-1]
    dual=[f[x]+slack[x] for x in X]
    assert min(p)>=0 and min(slack)>=0 and dot(p,f)==dot(n,dual)
    assert all(dot(dual,col)==0 for col in zip(*(G(x) for x in X)))
    for S in combinations(range(6),4):
        m=sum(1<<i for i in S)
        assert all(sum(p[x]-n[x] for x in X if (x&m)==t)==0 for t in X if not t&~m)
    b=anchor(n)
    assert p==fill(b,coords(p))
    assert dot(n,dual)==dot(b,dual)
    print("extremal coordinates",*coords(p))
    print("dual slack", " ".join(f"{i}:{v}" for i,v in enumerate(slack) if v))
    print("total",dot(p,f),"zero",p[0],"one",sum(p[x] for x in X if h(x)==1))
    return dot(p,f)

def coords(p):
    return [p[0]]+[p[1<<i] for i in range(6)]

def anchor(n):
    # m[x] counts rows whose nonzero positions are all in x.
    # Use only complements of size <=4. Set the seven unknowns to zero.
    b=[0]*64
    for x in X:
        if sum(bits(x))>=2:
            m=sum(n[y] for y in X if y&x==y)
            b[x]=m-sum(b[y] for y in range(x) if y&x==y)
    return b

def fill(b,v):
    return [b[x]+dot(G(x),v) for x in X]

def integer_tables(b):
    # Each pair gives z+s_i+s_j <= m[ij] by nonnegativity.
    m={(i,j):b[(1<<i)+(1<<j)] for i,j in combinations(range(6),2)}
    for z in range(min(m.values())+1):
        ranges=[range(1+min(m[k] for k in m if i in k)-z) for i in range(6)]
        for y in product(*ranges):
            if any(y[i]+y[j]+z>a for (i,j),a in m.items()):
                continue
            p=fill(b,[z,*y])
            if min(p)>=0:
                yield p

def actual(t):
    a,b,c,d,e,f=t
    return 4*((a*f-b*e+c*d)%3==0)+36*(not any(t))

def old(x):
    h0=h(x)
    z=[2-bits(x)[i]-bits(x)[5-i] for i in range(3)]
    u=h0*(2-h0)
    v=sum((not z[i])*z[i-1]*z[i-2] for i in range(3))
    return u,Q(v,4),Q(sum(1 for _ in combinations(range(sum(z)),4)),15)

def run(entries,panel,integer=False):
    data=[literal_eval(line) for line in Path(entries).read_text().splitlines()]
    rows=[r[-1] for r in data if r[0]==panel]
    assert rows and all(len(t)==6 and set(t)<={0,1,2} for t in rows)
    count=Counter(mask(t) for t in rows)
    n=[count[x] for x in X]
    print("panel",panel,sum(n))
    u,v,b=map(sum,zip(*(old(mask(t)) for t in rows)))
    print("actual lines",sum(map(actual,rows)),"C14.172",4*sum(n)-4*max(u,v)+36*b)
    f=list(map(objective,X))
    g=[-int(h(x)==1) for x in X]
    print("maximum lines")
    best=solve(n,f)
    print("maximum negative single-matching count")
    neg=solve(n,g)
    print("line mean upper",best/len(rows),"single-matching fraction lower",-neg/len(rows))
    if integer:
        tables=list(integer_tables(anchor(n)))
        print("integer tables",len(tables))
        for cost in (f,g):
            p=max(tables,key=lambda p:dot(p,cost))
            print("integer optimum",dot(p,cost),"coordinates",*coords(p))

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("entries",type=Path)
    parser.add_argument("panel",type=int)
    parser.add_argument("--integer",action="store_true",help="also enumerate integral completions, potentially slow")
    args=parser.parse_args()
    for x in X:
        u,v,b=old(x)
        assert max(u,v)<=int(h(x)==1) and b>=int(x==0)
        assert objective(x)==max(actual(t) for t in product(range(3),repeat=6) if mask(t)==x)
    run(args.entries,args.panel,args.integer)
