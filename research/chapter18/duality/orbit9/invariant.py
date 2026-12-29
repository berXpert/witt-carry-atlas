from early import exclude
from pair import *
from collections import defaultdict

def raw(line):
    z,w,C,G=parse(line)
    a,_=extend(C,G,243,w[-2:],1458)
    y=(G-int(w[-2])*mul(C,C,972))%3
    b=cube(y,1944)
    b[972:]=(b[972:]+int(w[-1])*mul(b,y,972))%3
    b[1458]=(b[1458]+int(a[0]))%3
    return a,b


def compare(a,b,A,B,d):
    assert not (a[:782+d]!=A[:782+d]).any()
    assert not (b[:1268+d]!=B[:1268+d]).any()
    n=1944-1268-d
    def jac(x,k):
        return x[k:k+n]*((k+np.arange(n))%3)%3
    def conv(x,y):
        return np.convolve(x[:n],y)[:n]%3
    det=(conv((a-A)[782+d:],jac(b,1268))-conv((b-B)[1268+d:],jac(a,782)))%3
    return np.flatnonzero(det)[0]+1268+d


def check(rows,V):
    for w in range(4):
        for n in (674,675):
            by=defaultdict(list)
            for z in range(968):
                v=V[z,w,:n].copy()
                v[1::2]=v[1::2]*int(next((r for r in v[1::2] if r),1))%3
                by[q12(z),trits(v)].append(z)
            bad=sorted(g for g in by.values() if len(set(map(q256,g)))>1)
            assert bad==([[248,249],list(range(256,968))] if n==674 else [])
        assert np.all(V[248:,w,135]==2)
        A=[raw(rows[z*4+w]) for z in range(968)]
        for prefix in {trits(x[:790]) for x,y in A[248:]}:
            exclude(np.frombuffer(prefix,dtype=np.uint8).astype(np.int32))
        for a,b in A[248:]:
            assert np.flatnonzero(a[:782]).tolist()[:3]==[0,648,720]
            assert a[648]==a[720] and not a[721:738].any()
            assert np.flatnonzero(a[:782]%3).tolist()==[j for j in [0,648,720,738,747,756,765,774] if a[j]]
            assert not b[1:486].any() and not b[:1268][1::3].any() and not b[:1268][2::3].any()
            assert a[782] and b[1268]
        assert compare(*A[248],*A[249],506)==1925
        for z in range(257,968):
            assert compare(*A[256],*A[z],522)==1941
        print('suffix',w,'projected cut 1943, raw last disagreements 1925 1941')
