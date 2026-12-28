"""Compare all zero representatives at full precision, then restrict."""
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'orbit5'))
from rows import np, extend, graph, silent, head, ghosts
from prefix import norm, motion
from exact import reduce

if not __debug__:
    raise RuntimeError("enable assertions")


def array(a):
    return np.frombuffer(a.encode(), dtype=np.uint8).astype(np.int32)-48


@lru_cache(None)
def canonical(raw):
    v = np.frombuffer(raw, dtype=np.uint8).astype(np.int32)
    assert motion(v,3698,11474)==153
    t, _ = reduce(v,3698,11474)
    return bytes(t.astype(np.uint8))


def representative(z):
    if z in (6, 9, 12):
        return z-1
    return min(z,14)


def run(path):
    words = silent(13)
    assert len(words)==4
    totals = defaultdict(list)
    counts = Counter()
    with open(path) as f:
        for k,line in enumerate(f):
            if line.startswith('fixed'):
                assert k==4*(int(line.split()[1])+1) and not f.read()
                assert k==3872
                print(line.strip())
                break
            z,w,a,b = line.split()
            z = int(z)
            assert (z,w)==(k//4,words[k%4]) and len(a)==len(b)==972
            aa,bb = extend(array(a),array(b),243,w[-2:],1458)
            if z in (0,1,2,3,4,14,15):
                u,v = ghosts('0'*z+w)
                assert np.array_equal(u,aa) and np.array_equal(v,bb)
            x,s,r,c,e,h = graph(aa,bb,729)
            assert r==27 and head(e)==(782,2) and head(h)==(782,1)
            v,l,i,j = norm(e,h,729,1458)
            assert (l,i,j)==(1268,3698,11474)
            assert [(int(d),int(v[d])) for d in np.flatnonzero(v[:145])] == (
                [(0,1),(108,1),(126,1),(135,x)] + ([(144,1)] if c==2 else []))
            # Independent evaluation of the single residue, without inversion.
            u = 2*e[782:927]%3
            a = np.zeros_like(u)
            a[0] = 1
            for bit in bin(143)[2:]:
                a = np.convolve(a,a)[:145]%3
                if bit=='1':
                    a = np.convolve(a,u)[:145]%3
            dr = (e[l:l+145]+h[l:l+145]) * ((j+np.arange(145))%3)
            assert 2*int(dr @ a[::-1])%3 == c-1
            t = canonical(bytes(v.astype(np.uint8)))
            assert t[1403-l]==x==s and t[1412-l]+1==c
            counts[w,x,s,c] += 1
            totals[w].append(t)
        else:
            raise AssertionError("missing fixed point")
    unsigned = defaultdict(set)
    for key,n in sorted(counts.items()):
        w,x,s,c = key
        jets = totals[w]
        first = {}
        for z,t in enumerate(jets):
            assert first.setdefault(t,z)==representative(z)
        assert len(first)==12 and len(set(t[:1413-l] for t in jets))==1
        for t,z in first.items():
            u = np.array(list(t))
            u[1::2] = x*u[1::2]%3
            unsigned[bytes(u.astype(np.uint8))].add((w,z))
        print(w,x,s,c,n,len(first))
        curve = [len(set(t[:d-l] for t in first)) for d in range(1413,1459)]
        changes = [(d,p) for d,p in enumerate(curve,1413)
                   if d==1413 or p!=curve[d-1414]]
        assert changes==[(1413,1),(1424,2),(1430,3),(1436,4),(1439,6),
                         (1442,7),(1445,8),(1448,9),(1451,10),(1454,11),(1457,12)]
        print('changes',changes)
    assert len(counts)==4
    assert Counter(map(len,unsigned.values()))=={1:12,2:18}
    print('without labels',len(unsigned),'signed orbits')
    for pair in sorted(sorted(group) for group in unsigned.values() if len(group)==2):
        print('joined',*pair)
    a,b = (totals[w][0] for w in words[:2])
    assert a[:1412-l]==b[:1412-l] and a[1412-l]!=b[1412-l]
    print('sharp pair',*words[:2],a[1412-l],b[1412-l])
    print('normalized inputs',canonical.cache_info().currsize)


if __name__=='__main__':
    run(sys.argv[2])
