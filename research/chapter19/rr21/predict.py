"""RR21. Reduce homogeneous monomials in four symbolic residual charts."""
from collections import Counter
from functools import lru_cache
from itertools import accumulate

if not __debug__:
    raise RuntimeError("enable assertions")


# Sparse direct product. Keys are chart and powers of x,y,v,u,b.
# x,y are units, v,u are ternary, b is idempotent.
@lru_cache(None)
def prod(i,j):
    a,c,v,u,b = (s+t for s,t in zip(i,j))
    return (a%2,c%2,v-2 if v>2 else v,u-2 if u>2 else u,min(b,1))


def add(*terms):
    out = Counter()
    for sign,p in terms:
        for k,t in p.items():
            out[k] += sign*t
    return {k:t%3 for k,t in out.items() if t%3}


def mul(p,q):
    out = Counter()
    for (r,i),a in p.items():
        for (s,j),b in q.items():
            if r==s:
                out[r,prod(i,j)] += a*b
    return {k:t%3 for k,t in out.items() if t%3}


def chart(r):
    one,x,y,v,u,b = [{(r,tuple(int(j==i) for j in range(5))):1}
                     for i in range(-1,5)]
    neg = lambda p: add((-1,p))
    plus = lambda p,q: add((1,p),(1,q))
    z = {}
    if r==3:  # 32814
        U = [x,z,z,x,z,plus(v,neg(y)),z,z,z,z,z,z,z,z,neg(x)]
        V = [x,neg(x),x,x,z,z,z,z,x,z,z,v,z,z,u]
    else:
        s = [y,x,neg(x)][r]
        w = z if r==0 else y
        U = [x,z,x,z,x,neg(mul(mul(x,s),w))]+[z]*8+[u]
        V = [s,neg(x),z,x,s,w]+[z]*9
        if r==2:
            U[8],V[8],U[11],V[11] = neg(x),x,v,neg(v)
            V[14] = neg(plus(x,u))
        else:
            D = v if r==0 else mul(x,b)
            V[14] = plus(mul(mul(s,x),u),D)
    return [one]+U+V


def insert(basis,p):
    while p:
        k = min(p)
        if k not in basis:
            basis[k] = add((p[k],p))
            return True
        p = add((1,p),(-p[k],basis[k]))
    return False


def data(cut):
    one,*p = [add(*[(1,col) for col in cols]) for cols in zip(*map(chart,range(4)))]
    x = p[0]
    neg = lambda a: add((-1,a))
    q = [x,neg(x),x,{}, {},p[5],x]+list(map(neg,p[22:]))+[x,{},x,{},{},{},neg(x),*p[22:]]
    q[8] = add((1,q[8]),(1,x))
    q[11] = add((1,q[11]),(-1,p[22]))
    q[14] = add((1,q[14]),(-1,p[23]),(-1,x))
    offsets = [-2187,-729,-243,-81,-27,*range(0,28,3)]
    coords = {'Z':one}
    defects = {}
    for i,a in enumerate(p):
        j = offsets[i%15]
        if j<=cut:
            coords['UV'[i//15]+str(j)] = a
            insert(defects,add((1,a),(-1,q[i])))
    delta = add((1,p[5]),(-1,p[22]))
    return coords,list(defects.values()),add((1,mul(delta,delta)),(-1,one))


def predict(cut):
    coords,linear,quad = data(cut)
    m = cut//3-1
    coeff = [1,2,1]
    for _ in range(m):
        coeff = [sum(([0,0]+coeff+[0,0])[i:i+3]) for i in range(len(coeff)+2)]
    grid = list(accumulate(coeff))
    print('cut',cut,'linear defects',len(linear))
    local = [{():coords['Z']}]
    K = {}
    candidates = 0
    print('d grid residual defect pooled | quotient monomials')
    for d in range(9):
        if d:
            residual,normal = {},{}
            for a,p in local[-1].items():
                for name,q in sorted(coords.items()):
                    if a and name<a[-1]:
                        continue
                    candidates += 1
                    t = mul(p,q)
                    if insert(residual,t):
                        normal[a+(name,)] = t
            local.append(normal)
            for g in linear:
                for p in local[d-1].values():
                    candidates += 1
                    insert(K,mul(g,p))
            if d>=2:
                for p in local[d-2].values():
                    candidates += 1
                    insert(K,mul(quad,p))
        assert candidates<=100000
        span = K.copy()
        rem = ['*'.join(a) or '1' for a,t in local[d].items() if insert(span,t)]
        h = len(local[d])
        assert len(span)==h
        print(d,grid[d],h,len(rem),grid[d]+len(K),'|',' '.join(rem) or '-')
        if d>=6 and h==len(local[d-1]) and not rem:
            break
    else:
        raise AssertionError('no stabilization')
    trials = 112*3**m
    print('sites',grid[-1]+h,'trials',trials,'loss',trials-grid[-1]-h)
    print('candidates',candidates)


if __name__=='__main__':
    predict(27)
    predict(24)
