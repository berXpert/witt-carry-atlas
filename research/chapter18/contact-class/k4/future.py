"""Sparse ratio, finite minimization and K2 initialization. Run in contact-class."""
from collections import defaultdict, deque
from itertools import product
import sys
sys.path[:0]=['k3','k2']
from sparse import advance, slots, words, rows, depth
from decode import machine, decode

if not __debug__:
    raise RuntimeError("enable assertions")
alphabet = machine['alphabet']


def ratio(A,B,m):
    # R(v) = x Y(xv)/X(xv), with Y_0 negated.
    x = A[0]
    v = [(-B[0])%3]
    for k in range(1,m+1):
        y = (B[k] if k<len(B) else 0)*x**k
        v.append((y-sum(x**(i+1)*A[i]*v[k-i] for i in range(1,min(k+1,len(A)))))%3)
    return x,tuple(v)


def update(r,p,q):
    z = (-r[0]-p)%3
    y = [(r[0]+p)%3,*r[1:]]
    d = [(p+q*z*y[0])%3]+[(q*z*c)%3 for c in y[1:]]
    out = []
    for k,c in enumerate(y):
        out.append((c-sum(d[i]*out[k-1-i] for i in range(k)))%3)
    return tuple(out)


def partition(keys):
    index = {}
    return [index.setdefault(k,len(index)) for k in keys]


def finite(m):
    # Independent first-slot observations and transitions on the lists.
    signed,plain,keys,trans = [],[],[],[]
    ids = {}
    states = [(x,t) for x in (1,2) for t in product(range(3),repeat=2*m+1)]
    for i,st in enumerate(states):
        ids[st]=i
    for x,t in states:
        A,B = [x,*t[:m]],list(t[m:])
        _,r = ratio(A,B,m)
        keys.append((x,r))
        s = B[0]
        hit = None
        if s:
            for k in range(m):
                c = ((1 if not k else -x*A[k]+s*B[k])+s*A[k+1]+x*B[k+1])%3
                u = (s*r[k]-int(k==0)+r[k+1])%3
                if c:
                    assert c==x**k*u%3
                    hit = (k,c)
                    break
                assert not u
        signed.append(hit or ('clear' if s else 'nontie'))
        plain.append(hit[0] if hit else signed[-1])
        succ = []
        for pair in alphabet:
            p,q = map(int,pair)
            a,b = advance(A,B,p,q)
            assert ratio(a,b,m)[1]==update(r,p,q)
            succ.append(ids[x,tuple(a[1:m+1]+b[:m+1])])
        trans.append(succ)
    if m==3:
        reverse = defaultdict(set)
        for i,row in enumerate(trans):
            for j in row:
                reverse[j].add(i)
        for x in (1,2):
            start = ids[x,(0,0,0,3-x,0,0,0)]
            todo = deque([start])
            dist = {start:0}
            while todo:
                i = todo.popleft()
                for j in reverse[i]:
                    if j not in dist:
                        dist[j]=dist[i]+1
                        todo.append(j)
            assert len(dist)==3**7
            print("reset",x,"radius",max(dist.values()))
    for name,outputs in [('plain',plain),('signed',signed)]:
        part = partition(outputs)
        sizes = [max(part)+1]
        while True:
            nxt = partition((part[i],tuple(part[k] for k in row)) for i,row in enumerate(trans))
            if nxt==part:
                break
            part = nxt
            sizes.append(max(part)+1)
        assert part==partition((x if name=='signed' and m>1 else 0,r) for x,r in keys)
        print('width',m,name,'lists',len(keys),'counts',sizes)


def distinguish(a,b):
    todo = deque([(a,b,'')])
    seen = set()
    while todo:
        i,j,w = todo.popleft()
        if (i,j) in seen:
            continue
        seen.add((i,j))
        (u,P),(v,Q) = [machine['states'][k] for k in (i,j)]
        if u!=v:
            return w,u,v
        todo.extend((p,q,w+d) for p,q,d in zip(P,Q,alphabet))
    raise AssertionError("identical states")


def starts():
    groups = defaultdict(list)
    for i,q in enumerate(machine['start']):
        w = format(i%32,'05b').translate(str.maketrans('01','12'))
        A,B = slots(w)
        for m in range(5):
            groups[m,i>=32,ratio(A,B,m)].append((w,q))
    for m in range(5):
        g = [v for (d,z,r),v in groups.items() if d==m]
        bad = [v for v in g if len(set(q for w,q in v))>1]
        print('seed width',m,'keys',len(g),'conflicting',len(bad),bad[:1])
    for i,w in enumerate(words(5)):
        a,b = machine['start'][i],machine['start'][i+32]
        if a==b:
            continue
        suffix,u,v = distinguish(a,b)
        print('zero-sensitive',w,suffix,u,v)
        assert u and v and min(u[0],v[0])>=0
        assert decode(w+suffix)[:2]==tuple(u) and decode('0'+w+suffix)[:2]==tuple(v)


def controls():
    u,v = ('111112111','111221111')
    assert slots(u)!=slots(v)
    assert ratio(*slots(u),8)==ratio(*slots(v),8)
    for w in (u,v):
        print('proper',w,slots(w),ratio(*slots(w),8))
    for v,w,pair in [('11122221122','12112112221','12'),
                     ('1211211222112','1221121211111','22')]:
        for n in (0,1,2,10):
            a,b = [t[0]+'2211'*n+t[1:] for t in (v,w)]
            assert ratio(*slots(a),len(a))!=ratio(*slots(b),len(b))
            assert rows(*slots(a))[0]==rows(*slots(b))[0]
            print('padded',n,v,*(depth(rows(*slots(t+pair))[0]) for t in (a,b)))
    for d in '12':
        w = '1111'+d+'112211'+'2211'*2+'112111121222'
        print('cycle33',d,decode(w))


if __name__=='__main__':
    starts()
    controls()
    for m in range(1,5):
        finite(m)
