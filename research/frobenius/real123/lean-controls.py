"""Constant-field control independent of the Hahn solver. Python 3 stdlib."""
from itertools import product

# F729 = F3[d,i] / (d³-d-1,i²+1), coordinates 1,d,d²,i,id,id².
def add(x,y):
    return tuple((a+b)%3 for a,b in zip(x,y))

def scale(m,x):
    return tuple(m*a%3 for a in x)

def cube(x):
    a,b,c,h,j,k=x
    # d -> d+1, i -> -i.
    return tuple(t%3 for t in (a+b+c,b+2*c,c,-h-j-k,-j-2*k,-k))

def delta(x):
    return add(cube(x),scale(-1,x))

def trace(x,m):
    z=zero
    for _ in range(m):
        z=add(z,x)
        x=cube(x)
    return z

zero=(0,)*6
one=(1,0,0,0,0,0)
d=(0,1,0,0,0,0)
U=(2,0,1,0,0,0)
V=(0,1,2,0,0,0)
W=(2,2,0,0,0,0)
if not __debug__:
    raise RuntimeError("Enable assertions")
for m in (3,6):
    field={x+(0,)*(6-m) for x in product(range(3),repeat=m)}
    image=field
    for r in range(1,5):
        image={delta(x) for x in image}
        assert len(image)==3**(m-min(r,3))
        if r==1:
            assert image=={x for x in field if trace(x,m)==zero}
    D={x for x in field if delta(x)==one}
    assert D=={add(d,scale(k,one)) for k in range(3)}
    out=set()
    for j in range(3):
        C=add(U,add(scale(j,V),scale(j*j,W)))
        for k in range(3):
            assert trace(C,m)==scale((m//3)*(j-1),one)
            roots={x for x in field if delta(x)==C}
            assert roots==(D if j==1 else set())
            out.update((add(d,scale(k,one)),x) for x in roots)
            C=cube(C)
    assert len(out)==9
    for t in range(3):
        pairs={(a,b) for a,b in out if add(a,scale(-1,b))==scale(-t,one)}
        assert len(pairs)==3 and {(cube(a),cube(b)) for a,b in pairs}==pairs
        assert all(a!=cube(a) for a,b in pairs)
    print(f"F_{3**m}: kernels, image, traces, root sets and orbits passed")
