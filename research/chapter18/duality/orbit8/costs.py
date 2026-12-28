import src
from child import parse, child, trits, normalize, q12, np, canonical, flip
from collections import defaultdict
from multiprocessing import Pool


def one(line):
    z,w,A,B=parse(line)
    e,r,i,j=child(w,A,B,1)
    return trits(normalize(e,r,i,j))


def profile(b):
    bins=defaultdict(list)
    for z in range(258):
        for w in range(4):
            s=b[z,w].tobytes()
            bins[w,q12(z)].append(min(s,flip(s)))
    was=None
    for n in range(191,677):
        size={k:len({s[:n] for s in group}) for k,group in bins.items()}
        m=max(size.values())
        assert all(size[w,14]==m for w in range(4))
        cost=tuple(next(k for k in range(8) if 3**k>=a) for a in (m,2*m))
        if cost!=was or n==676:
            print('cut',n+3698,'largest',m,2*m,'trits',*cost)
        was=cost
    assert m==242


if __name__=='__main__':
    with Pool(4) as pool,open(src.sys.argv[1]) as f:
        a=list(pool.map(one,f.readlines()[:258*4],chunksize=10))
        reps=dict(pool.map(canonical,[(1,k) for k in sorted(set(a))],chunksize=4))
    b=np.array([list(reps[1,k]) for k in a],dtype=np.uint8).reshape(258,4,676)
    profile(b)
