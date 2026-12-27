"""Classes are represented by trits on noncube slots in absolute degree."""
from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parents[1]
arc = run_path(str(root/'arcs/check.py'))
support = run_path(str(root/'support/check.py'))
machine = run_path(str(root/'decoder/deep.py'))['machine']
digits = (1,2)


def jets(cap, length):
    step,read,initial = machine(cap)
    def visit(w,state):
        kids = step(state)
        if len(w) < length:
            for i in digits:
                yield from visit(w+str(i),kids[i])
            return
        A = read(state)
        B = [(z-x)%3 for x,z in zip(A,read(kids[0]))]
        yield w,A,B
    yield from visit('',initial)


def project(row, start=0):
    return tuple((i,x%3) for i,x in enumerate(row,start) if i%3 and x%3)


def cut(C,n):
    return tuple((i,c) for i,c in C if i<n)


def shift(C,m,a):
    return tuple((i+m,a*c%3) for i,c in C if a*c%3)


def image(x,beta,C,m,a,b):
    z = (beta-a)%3
    return x,z,shift(C,10*m,a*x*(1+b*z))


def raw(A,B,m):
    x,beta = A[2*m],B[4*m]
    P = arc['power'](A[2*m:len(A)-2*m],2,3)
    return x,beta,project([beta*y-t for t,y in zip(P,B[4*m:])],4*m)


def refined(A,B,m,a,b):
    x,beta = A[2*m],B[4*m]
    P = arc['power'](A[2*m:len(A)-2*m],2,3)
    Y = [(y-a*t)%3 for t,y in zip(P,B[4*m:])]
    D = [x*(a*t-b*y) for t,y in zip(arc['power'](P,2,3),arc['power'](Y,2,3))]
    return x,(beta-a)%3,project(D,14*m)


def small():
    # An explicit failure beyond the leading precision, independent ghost rows.
    pair = arc['ghost_reader'](151)
    out = []
    for w in ('12221','12222'):
        A,B = pair(w)
        x,t,C = raw(A[:62],B[:62],9)
        D = raw(*pair(w+'12'),27)
        assert D == refined(A[:62],B[:62],9,1,2)
        out.append(((x,t,cut(C,50)),D[2]))
    assert out[0][0] == out[1][0] and out[0][1] != out[1][1]
    print('beyond the leading cutoff',out)


def calculate():
    rows = {}
    sources = {}
    for w,A,B in jets(492,9):
        x,t,C = raw(A,B,81)
        sources[w] = (x,t,cut(C,458))
        for a,b in product(digits,repeat=2):
            mid = refined(A,B,81,a,b)
            assert (*mid[:2],cut(mid[2],1268)) == image(*sources[w],81,a,b)
            rows[w+str(a)+str(b)] = mid
    assert len(rows)==2048
    for p,q,n,ab in [('111212211','212111211',405,'22'),
                     ('111112111','111112122',458,'11')]:
        assert cut(sources[p][2],n)==cut(sources[q][2],n)
        assert cut(rows[p+ab][2],n+810)!=cut(rows[q+ab][2],n+810)
        for w in (p,q):
            print('sign witness',w,ab,sources[w][:2],cut(sources[w][2],n)[:1],
                  cut(rows[w+ab][2],n+810)[:1])
    return sources,rows


def compose(sources,rows):
    # Group the output by final digit, predicate, and first visible endpoint.
    counts = Counter()
    count = 0
    for word,A,B in support['histories'](6):
        w = word[:-4]
        a,b,c,d = map(int,word[-4:])
        x,beta,C = sources[w]
        mid = rows[word[:-2]]
        final = image(*mid,243,c,d)
        z = (beta-a)%3
        s = (z-c)%3
        assert (x,s)==(A[0],B[0])==final[:2]
        scalar = a*c*(1+b*z)*(1+d*s)
        assert cut(final[2],3698)==shift(C,3240,scalar)
        count += 1
        if not s:
            continue
        G,F = support['read'](A,B)
        exception = (G[1]+G[0])%3 == G[2] == F[1] == F[2] == 0
        first = final[2][0][0] if final[2] else 3733
        band = 'early' if first<3698 else 'late' if first<3733 else 'zero'
        counts[d==s,exception,band] += 1
        if band=='late' and counts[d==s,exception,band] == 1:
            print('first late',word,first,'intermediate sign',z,'digit',b)
    print('two pairs',count,'ties',sum(counts.values()))
    for k,v in sorted(counts.items()):
        print(*k,v)
    assert counts[False,True,'zero']==50


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    small()
    sources,rows = calculate()
    compose(sources,rows)
