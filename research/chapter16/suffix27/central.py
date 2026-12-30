"""Central columns of ternary numerical probes after interpolation in the suffix."""
from itertools import product
from pathlib import Path
import sys


def interpolate(values, q):
    """Coefficient at exponent string e occupies index int(e,3)."""
    vals = list(values)
    assert len(vals)==3**q
    for b in range(q):
        k = 3**b
        for w in range(0, len(vals), 3*k):
            for v in range(w,w+k):
                x, y, z = vals[v],vals[v+k],vals[v+2*k]
                vals[v+k] = (z-y)%3
                vals[v+2*k] = (-x-y-z)%3
                assert all((x+vals[v+k]*t+vals[v+2*k]*t*t)%3==u
                           for t,u in enumerate((x,y,z)))
    return vals


def rank(columns):
    basis = {}
    for column in columns:
        v = list(column)
        for i,x in enumerate(v):
            if not x:
                continue
            if i not in basis:
                basis[i]=[z*x%3 for z in v]
                break
            v[:] = [(z-x*y)%3 for z,y in zip(v,basis[i])]
    return len(basis)


def inspect(raw,n):
    j=(n-1)//2
    a=3**j
    q=n-j-1
    s=3**(n-j)
    assert len(raw)==len({tuple(x) for x in raw})==3**n
    assert all(len(x)==n and max(x)<=2 for x in raw)
    for l in range(n):
        step=3**(n-l-1)
        assert all(v[l]==(raw[b-b%(3*step)][l]+(-1)**(n-l)*(b//step%3))%3
                   for b,v in enumerate(raw))
    base=[[1]*a]+[[raw[x*s][k] for x in range(a)] for k in range(j)]
    assert rank(base)==j+1
    dense=[]
    for i in range(j+1,n+1):
        rows=[interpolate((raw[x*s+y*3**(n-i+1)][i-1] for y in range(3**(i-j-1))),i-j-1)
               for x in range(a)]
        dense.append([row[-1] for row in rows])
    cols=list(zip(*rows))
    assert dense[-1]==list(cols[-1])
    idx=list(product(range(3),repeat=q))
    old=base+dense
    d=rank(old)
    assert d==n+1
    groups = {}
    for e,col in zip(idx,cols):
        key = tuple(e.count(x) for x in range(3))
        if key!=(0,0,q):  # the last all-square contraction already lies in old
            groups.setdefault(key,[]).append(col)
    defects=[]
    balanced=[]
    union=[]
    for key, fam in groups.items():
        u=rank(old+fam)-d
        if u<min(a-d,len(fam)):
            defects.append((key,len(fam),u))
        if max(key)-min(key)<=1:
            balanced.append((len(fam),u))
            union.extend(fam)
    print(n,j,d,len(groups),"balanced",balanced,"union",len(union),
          rank(old+union)-d,"exceptions",defects)
    if n==6:
        assert defects==[((1,0,2),3,1)]
        fam=groups[1,0,2]  # 022, 202, 220
        assert all(rank(old+[col])==d+1 for col in fam)
        for col,coef in ((1,(0,0,1,1,1,1,0)),(0,(2,2,2,1,0,0,1))):
            assert all((z-x-sum(y*t for y,t in zip(v,coef)))%3==0
                       for z,x,*v in zip(fam[2],fam[col],*old))
    else:
        assert not defects


def six():
    """Rebuild all six probes from the complete Chapter 15 ghost calculation."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'chapter15' / 'review'))
    from check import response
    slots = [3**7 - 3**i - 2*(7-i) for i in range(1,7)]
    for word in product('012', repeat=6):
        row = response(''.join(word))
        yield [row[k] for k in slots]


if __name__ == '__main__':
    if not __debug__ or len(sys.argv)!=2:
        raise SystemExit("Run with assertions enabled and TABLE_DIRECTORY or --six")
    if sys.argv[1]=='--six':
        inspect(list(six()),6)
    else:
        for n in range(5,11):
            table = Path(sys.argv[1])/('table'+str(n))
            inspect([list(map(int,row)) for row in table.read_text().splitlines()],n)
