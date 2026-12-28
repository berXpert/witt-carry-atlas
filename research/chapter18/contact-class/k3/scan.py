"""K3 word data. Run from contact-class with a fast_suffix executable."""
from collections import defaultdict, Counter
from itertools import product, combinations
from subprocess import check_output
import sys
import numpy as np

if not __debug__:
    raise RuntimeError("enable assertions")


def ghosts(words,cap):
    req = ''.join(f'{w} {cap} 2\n' for w in words)
    rows = check_output([sys.argv[1]],input=req.encode()).splitlines()
    assert len(rows)==len(words)
    for w,row in zip(words,rows):
        a,b = [np.frombuffer(t,dtype=np.uint8).astype(np.int32)-48 for t in row.split()]
        assert len(a)==len(b)==cap+1
        yield w,a,b


def mul(a,b,n):
    # Inputs are reduced trits, so every sum fits int32.
    return np.convolve(a[:n],b[:n])[:n]%3


def cube(a,n):
    v = np.zeros(n,dtype=np.int32)
    v[::3] = a[:len(v[::3])]
    return v


def extend(a,b,m,i,j):
    # Stripped A,B known to relative precision 4m, outputs to 6m.
    n = 6*m
    y = (b[:4*m]-i*mul(a,a,4*m))%3
    X = cube(a,n)
    a4 = mul(X,a,4*m)
    X[2*m:] += i*a4-j*mul(y,y,4*m)
    X[4*m:] += mul(a4,a,2*m)
    W = cube(y,n)
    W[4*m:] += j*mul(W,y,2*m)
    return X%3,W%3


def trits(a):
    return a.astype(np.uint8).tobytes()


def graph(a,b,m):
    n = 2*m
    a,b = a[:n],b[:n]
    x,s = int(a[0]),int(b[0])
    assert x and s
    a2 = mul(a,a,n)
    E = (s*b-a2)%3
    assert not E[:2*m//3].any()
    # Modulo t^(16m), H = A^5 B + E^3, starting at 14m.
    h = mul(mul(a2,b,n),cube(a,n),n)
    h = (h+cube(E,4*m)[n:])%3
    assert h.any()
    full = trits(h)
    E[::3] = h[::3] = 0
    return x,s,14*m+next(i for i,c in enumerate(full) if c),trits(E),trits(h),full


def collect(length):
    m = 3**(length//2)
    words = ['0'*z+''.join(p) for p in product('12',repeat=length) for z in range(5)]
    data,children = {},{}
    cap = (8 if length==9 else 6)*m-1
    for w,A,B in ghosts(words,cap):
        a,b = A[2*m:],B[4*m:]
        if b[0]:
            data[w] = graph(a,b,m)
        if length==9:
            for i,j in product((1,2),repeat=2):
                if i!=b[0]:
                    X,W = extend(a,b,m,i,j)
                    children[w+str(i)+str(j)] = graph(X,W,3*m)
    return data,children


def head(p):
    return next(((i,c) for i,c in enumerate(p) if c),None)


def filtration(row,m):
    x,s,d,e,h,_ = row
    a = head(e)
    sig = [x,s,a,head(h)]
    if not a:
        return tuple(sig)
    i,u = a
    seen = bytearray(h)
    while head(seen):
        j,v = head(seen)
        k = 10*m+j-i
        if k<=0 or k%3 or j<i:
            break
        power = 1
        while k%(3*power)==0:
            power *= 3
        del seen[j+power:]
        for l in range(j,len(seen)):
            seen[l] = (seen[l]-v*u*e[i+l-j])%3
        sig.append((k,len(seen),head(seen)))
    return tuple(sig)


def pairs(data,key):
    groups = defaultdict(list)
    for w,row in data.items():
        groups[key(row)].append(w)
    return [(v,w) for group in groups.values() for v,w in combinations(group,2)
            if data[v][2]!=data[w][2]]


def compare(data,m):
    fixed = pairs(data,lambda r:(r[0],r[1],r[4]))
    heads = pairs(data,lambda r:(r[0],r[1],head(r[3]),head(r[4])))
    left = pairs(data,lambda r:filtration(r,m))
    print('scale',m,'ties',len(data),'fixed H',len(fixed),'heads',len(heads),'left',len(left))
    assert not fixed and not left
    sig = {w:filtration(r,m) for w,r in data.items()}
    stages = Counter()
    for v,w in heads:
        a,b = sig[v],sig[w]
        k = next(k for k in range(4,min(len(a),len(b))) if a[k]!=b[k])
        assert a[k][:2]==b[k][:2]
        stages[k-3,a[k][0],a[k][1]] += 1
    print('first separation (stage, shift, relative cut)',sorted(stages.items()))


def descent(data,children,m):
    for mode,key in [('full',lambda h:h),('negative',lambda h:h[:m]),
                     ('lead',head)]:
        seen = {}
        conflicts = []
        for w,(x,s,d,e,h,H) in data.items():
            outputs = tuple(children[w+str(3-s)+j][2] for j in '12')
            v,t = seen.setdefault((x,s,key(H)),(w,outputs))
            if t!=outputs:
                conflicts.append((v,w,t,outputs))
        print('parent',m,mode,len(seen),'conflicting rows',len(conflicts),conflicts[:1])


def run():
    all_data = {}
    for length in (5,7,9):
        data,children = collect(length)
        all_data[3**(length//2)]=data
    all_data[243]=children
    assert [len(d) for d in all_data.values()]==[120,400,1760,6720]
    for m,data in all_data.items():
        compare(data,m)
        if m<243:
            descent(data,all_data[3*m],m)
    return all_data


if __name__=='__main__':
    run()
