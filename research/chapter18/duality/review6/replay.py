import sys
sys.path.insert(0,'../orbit5')
import numpy as np
from rows import extend, graph, head, silent, root, run_path, mul, cube
from collections import Counter
from prefix import motion
from normalize import normalize

def make(n=692):
    words=silent(15)
    step,read,state=run_path(str(root/'decoder/deep.py'))['machine'](n)

    for z in range(1000):
        packets={}
        cache={'':state}
        def descend(w):
            if w not in cache:
                for d,r in enumerate(step(descend(w[:-1]))):
                    cache[w[:-1]+str(d)]=r
            return cache[w]
        for w in sorted(set(w[:9] for w in words)):
            a=np.array(read(descend(w)),dtype=np.int32)
            b=(np.array(read(descend(w+'0')),dtype=np.int32)-a)%3
            packets[w]=np.stack((a[162:531],b[324:693]))
        yield z,packets
        nxt=cache['0']
        if nxt==state:
            assert z == 341
            return
        state=nxt
    raise AssertionError

def fill(a,n):
    b=np.zeros(n,dtype=np.int32)
    b[:len(a)]=a
    return b

def up(a,b,m,pair,n):
    i,j=map(int,pair)
    h=n-2*m
    assert len(a)==len(b)==h
    y=(b-i*mul(a,a,h))%3
    x,v=cube(a,n),cube(y,n)
    a4=mul(x,a,h)
    x[2*m:]+=i*a4-j*mul(y,y,h)
    x[4*m:]+=mul(a4,a,n-4*m)
    v[4*m:]+=j*mul(v,y,n-4*m)
    return x%3,v%3

def short(a,b,w):
    a,b=up(a,b,81,w[9:11],531)
    d,r=up(a,b,243,w[11:13],1017)
    # Complete the noncube part of r through relative degree 1502.
    y=(b-int(w[11])*mul(a,a,531))%3
    r=cube(y,1503)
    r[972:]=(r[972:]+int(w[12])*mul(r,y,531))%3
    l=(r[:1017]-int(w[13])*mul(d,d,1017))%3
    a,b=extend(fill(d,1503),r,729,w[-2:],2961)
    x,s,h,c,e,_=graph(a,b,2187)
    i,t=head(e)
    assert h<=51
    assert (i==2350 and h==0) or (i in (2674,2690,2728) and (1+int(w[-1])*s)%3==0)
    if i!=2690:
        assert {2350:0,2674:3,2728:9}[i]==h
        return h,i,None,None
    # [R] = -x*j*s*t^2916 [l].
    res=(-x*int(w[-1])*s*l)%3
    res[::3]=0
    assert head(res)[0]==746
    v=normalize(e[i:],res[746:],4*2187+i,14*2187+3662)
    assert set(np.flatnonzero(v)) <= {0,162,216,270}
    assert (0 if v[162] else 27 if v[270] else 51)==h
    return h,i,v.astype(np.int32).tobytes(),(x,s,e[i:].astype(np.int8).tobytes())

def block(args):
    _,packets,words=args
    return [(w,short(*packets[w[:9]],w)) for w in words]

def verify(inputs):
    from multiprocessing import Pool
    words=silent(15)
    assert len(words)==56
    counts=Counter()
    vectors=set()
    fixed={}
    sharp={}
    with Pool(4) as pool:
        for z,results in enumerate(pool.imap(block,((z,p,words) for z,p in inputs))):
            for w,(h,i,v,key) in results:
                counts[i,h]+=1
                if v is None:
                    continue
                assert fixed.setdefault(key,h)==h
                if v not in vectors:
                    assert motion(np.frombuffer(v,dtype=np.int32),4*2187+2690,14*2187+3662)==271
                    vectors.add(v)
                if z==0 and w in ('121211212222111','121221212222111'):
                    sharp[w]=np.frombuffer(v,dtype=np.int32)
    assert z==341
    print('through fixed point',z,'cases',sum(counts.values()))
    print('head, offset and count',sorted(counts.items()))
    print('normalized residuals',len(vectors),'fixed E tails',len(fixed))
    a,b=sharp.values()
    assert np.array_equal(np.flatnonzero(a-b),[270])
    print('sharp pair at 3932',a[-1],b[-1])

if __name__=='__main__':
    verify(make())
