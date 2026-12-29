import sys
sys.path.insert(0,'../orbit9')
from invariant import raw
from pair import trits,normalize,canon,np,q256
from rows import silent,head
from collections import defaultdict
from multiprocessing import Pool

def scan(line):
    a,b=raw(line)
    a[::3]=b[::3]=0
    i,x=head(a);j,y=head(b)
    assert i==782 and j==1268
    return x,y,trits(normalize(a[i:],b[j:],2240,4184))

def certify(rows):
    """Resolve the remaining comparisons and construct both last-pair matches."""
    from early import exclude
    from invariant import compare
    for w in range(4):
        pieces=[raw(rows[4*z+w]) for z in range(248,968)]
        for prefix in {trits(a[:790]) for a,b in pieces}:
            exclude(np.frombuffer(prefix,dtype=np.uint8).astype(np.int32))
        for a,b in pieces:
            assert np.flatnonzero(a[:782]).tolist()[:3]==[0,648,720]
            assert a[648]==a[720] and not a[721:738].any()
            assert all((1458+j)%9==0 for j in np.flatnonzero(a[:782]))
            assert not b[1:486].any() and not b[:1268][1::3].any() and not b[:1268][2::3].any()
            assert a[782] and b[1268]
        assert compare(*pieces[0],*pieces[1],506)==1925
        for p in pieces[9:]:
            assert compare(*pieces[8],*p,522)==1941
        # Parameter from z = 256 to 257, stripped by t^522.
        for face in (0,1):
            n=154
            J=[]
            D=[]
            for o,src,dst in zip((782,1268),pieces[8],pieces[9]):
                J.append(src[o:o+n]*((o+np.arange(n))%3)%3)
                D.append((dst-src)[o+522:]%3)
            u=np.zeros(n,dtype=np.int32)
            for i in range(n):
                err=D[face][i]-u[:i]@J[face][i:0:-1]
                u[i]=err*J[face][0]%3
            defects=[(d-np.convolve(u,j)[:n])%3 for d,j in zip(D,J)]
            assert not defects[face].any()
            assert np.flatnonzero(defects[1-face])[0]==151
        print('suffix',w,'raw first defects',1925,1941,'both extensions verified')

def analyze(keys):
    # No sign or other parent information in the lookup key.
    for k,(x,y,v) in enumerate(keys):
        assert (x,y)==((1,2) if k%4<2 else (2,1))
        assert v[135]==2 and not any(v[1:135:2])
    for n in (674,675,676):
        by=defaultdict(list)
        for k,(x,y,v) in enumerate(keys):
            z,w=divmod(k,4)
            by[x,y,v[:n]].append((w,z))
        bad=sorted(g for g in by.values() if len({(w,q256(z)) for w,z in g})>1)
        expected=[[(w,z) for z in group] for w in range(4)
                  for group in ((248,249),range(256,968))]
        assert bad==(expected if n==674 else [])
        assert len(by)==(1016 if n==674 else 1024)
        print('projected width',n,'classes',len(by),'conflicts',len(bad))
    # Only 1024 distinct leaves. Count unequal prefixes in sorted order.
    from collections import Counter
    events=Counter()
    leaves=sorted(set(keys))
    for (x,y,v),(a,b,u) in zip(leaves,leaves[1:]):
        if (x,y)!=(a,b):
            events[1]+=1
        else:
            first=next(k for k in range(676) if v[k]!=u[k])
            events[first+1]+=1
    total=1
    for n in sorted(events):
        total+=events[n]
        print('width',n,'classes',total)
    assert total==1024

if __name__=='__main__':
    rows=open(sys.argv[1]).readlines()
    assert rows.pop().strip()=='fixed 967' and len(rows)==3872
    W=silent(13)
    for k,l in enumerate(rows):
        z,w,a,b=l.split()
        assert (int(z),w)==(k//4,W[k%4]) and len(a)==len(b)==972
    with Pool(4) as pool:
        vals=pool.map(scan,rows,chunksize=16)
        vs=sorted({v for x,y,v in vals})
        d=dict(zip(vs,pool.map(canon,vs,chunksize=5)))
    keys=[(x,y,d[v]) for x,y,v in vals]
    analyze(keys)
    certify(rows)
