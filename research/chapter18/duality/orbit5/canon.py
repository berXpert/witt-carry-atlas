from scan import groups
from rows import root, np, head, run_path
from collections import Counter

ops = run_path(str(root/'duality/orbit4/check.py'))


def canonical(e,h,m):
    i,a = head(e)
    j,b = head(h)
    assert i==j and i>=m
    r = (h-a*b*e)%3
    if not r.any():
        return ()
    l,y = head(r)
    n = len(h)-l
    v = ops['normalize'](e[i:i+n].astype(np.int64), r[l:].astype(np.int64), 4*m+i,14*m+l)
    pivots,free,z = ops['stabilizer'](4*m+i,14*m+l,v)
    return tuple((int(k)+l,int(z[k])) for k in np.flatnonzero(z)),tuple(k+l for k,d in pivots)


def analyze(data,m):
    by={}
    for sign in (1,-1):
        cases = list(groups(data,m,sign))
        for w,z,d,k,l in cases:
            for v,eps in ((w,1),(z,sign)):
                if (v,eps) not in by:
                    a,b = data[v][4].copy(),data[v][5].copy()
                    a[1::2]=eps*a[1::2]%3
                    b[1::2]=eps*b[1::2]%3
                    by[v,eps]=canonical(a,b,m)
        hist=Counter(min(set(by[w,1][0])^set(by[z,sign][0]))[0] for w,z,d,k,l in cases)
        assert hist == ({1412:50} if sign==1 else {1403:50})
        print('first separate',sign,sorted(hist.items()))
    orbits=len({(data[w][:2],k[0]) for (w,s),k in by.items() if s==1})
    if len(next(iter(data.values()))[4]) < 2*m:
        print(orbits,'orbits at the reduced cut')
        return
    assert orbits==20
    print('20 tangent orbits with signs fixed')
    for w in sorted(data):
        print(w, data[w][3], len(by[w,1][1]))
