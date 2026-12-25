"""Retrospective four-sign replay on both previous abstentions."""
from roots import base, neg, sys
sys.path.insert(0,str(base/'states'))
from seed import rows, square


def step(a,b,p,q,n):
    def cube(x):
        z = [0]*n
        for i in range(min(len(x),(n+2)//3)):
            z[3*i] = x[i]
        return z

    def sq(x):
        r = square(x,n)
        return r+[0]*(n-len(r))

    a = list(a)+[0]*(n-len(a))
    b = list(b)+[0]*(n-len(b))
    aa = sq(a)
    x = [(y-p*u)%3 for y,u in zip(b,aa)]
    a3 = cube(a)
    a4 = sq(aa)
    # 2 = -1, so A^5 = (A^3)^2 + (A^2)^2 - (A^3+A^2)^2.
    mixed = sq([(i+j)%3 for i,j in zip(a3,aa)])
    A = [(u+p*v+h+v-m-q*y)%3 for u,v,h,m,y in zip(a3,a4,sq(a3),mixed,sq(x))]
    B = [(u+q*v)%3 for u,v in zip(cube(x),sq(sq(x)))]
    return A,B


todo = {}
for line in (base/'panel/frozen.txt').read_text().splitlines():
    w, _, label, c, *_ = line.split()
    if label == 'unknown':
        for x in (w,neg(w)):
            todo[x[:15]] = (x,3*(int(c)//69))
assert len(todo)==4
for v,(w,d) in sorted(todo.items()):
    _,a,b = next(rows(15,4*d,{v}))
    assert a[d] and not any(a[:d]) and not any(b[:2*d])
    p,q,r,s = map(int,w[15:])
    a,b = step(a,b,p,q,9*d)
    a,b = step(a,b,r,s,24*d)
    aa = square(a,24*d)
    print(w,*(next(i for i,(x,y) in enumerate(zip(b,aa)) if (x-c*y)%3)
              for c in (1,2)))
