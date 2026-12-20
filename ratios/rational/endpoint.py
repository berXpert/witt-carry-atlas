"""Small ghost computations from exact integer lifts, independent of the carry formulas."""
def product(p,q):
    z={}
    for i,x in p.items():
        for j,y in q.items():
            if i+j<=K:z[i+j]=z.get(i+j,0)+x*y
    return z

def rows(word):
    # Constant terms cancel, so only use positive terms in the ghost residual.
    p=[{0:1,1:1}]
    for i,b in enumerate(word+'00',1):
        z={3**i:1} if 3**i<=K else {}
        for l,f in enumerate(p):
            f=p[l]=product(product(f,f),f)
            for j,a in f.items():
                if j:z[j]=z.get(j,0)-3**l*a
        assert all(a%3**i==0 for a in z.values())
        f={j:a//3**i%3 for j,a in z.items() if (a//3**i)%3}
        p.append({0:int(b),**f})
        yield f

K=90
def check(word,d,e=None):
    *prefix,x,y=rows(word)
    delta={i:(y.get(i,0)-x.get(i,0))%3 for i in range(1,K+1)}
    assert min(x)==d
    if e is not None:
        assert next(i for i,a in delta.items() if a)==e
    print(word,'d',d,'e',e,'change terms through 90:',[(i,a) for i,a in delta.items() if a][:5])
    return delta
check('121',6,12)
check('121010110',84)
check('12011',18,24)
check('120110',18,54)
a=check('1201100',18,72)
b=check('1201101',36,76)
c=check('1201102',36,72)
assert a[72]==2 and b[72]==0 and c[72]==1
check('12011001',36,72)
check('12011002',36,72)
