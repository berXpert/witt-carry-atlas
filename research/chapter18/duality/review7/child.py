import sys
sys.path.insert(0,'../orbit5')
from rows import np, head, extend, cube, mul, silent, check_output
from exact import reduce
from normalize import normalize

if not __debug__:
    raise RuntimeError("enable assertions")

def unpack(s):
    return np.frombuffer(s.encode(),dtype=np.uint8).astype(np.int32)-48

def child(w,A,B,sign):
    a,b=extend(A,B,243,w[-2:],1458)
    s=int(a[0]); assert s==b[0]
    p,q=3-s,sign*s%3
    i=2240 if sign<0 else 2726
    y=(B-int(w[-2])*mul(A,A,972))%3
    d=cube(y,1944)
    d[972:]=(d[972:]+int(w[-1])*mul(d,y,972))%3
    assert np.array_equal(b,d[:1458])
    c=np.zeros_like(d)
    c[:1458]=a
    X,W=extend(c,d,729,str(p)+str(q),3402)
    assert W[0]==p
    e=(-s*W-mul(X,X,3402))%3
    e[::3]=0
    assert head(e)==(i,2 if sign<0 else 1)
    # Both factors need tails below 2916. W additionally needs its noncubes.
    Y=(b+s*mul(a,a,1458))%3
    V=cube(Y,4374)
    V[2916:]=(V[2916:]+q*mul(V,Y,1458))%3
    V[0]=0
    Z=mul(X,X,2916); Z[0]+=1
    r=s*mul(Z,V,4374)%3
    r[::3]=0
    assert head(r)==(3698,1)
    return e[i:i+676],r[3698:],4*2187+i,14*2187+3698

def parse(row):
    z,w,a,b=row.split()
    return int(z),w,unpack(a),unpack(b)

def trits(a):
    return a.astype(np.uint8).tobytes()

def check(line):
    z,w,A,B=parse(line)
    out=[]
    for sign in (-1,1):
        e,r,i,j=child(w,A,B,sign)
        v=normalize(e,r,i,j)
        out.append(trits(v))
    return z,w,out

def canonical(key):
    sign,b=key
    i=10988 if sign<0 else 11474
    a=np.frombuffer(b,dtype=np.uint8).astype(np.int32)
    c,_=reduce(a,i,34316)
    return key,trits(c)

def q12(z):
    return z-1 if z in (6,9,12) else min(z,14)

def q256(z):
    return z-1 if z in (252,255) else min(z,257)

def flip(v):
    a=np.frombuffer(v,dtype=np.uint8).copy()
    a[1::2]=2*a[1::2]%3
    return a.tobytes()

def analyze(data,results):
    words=silent(13)
    assert len(words)==4 and len(data)==3872
    assert [(z,w) for z,w,v in data]==[(z,w) for z in range(968) for w in words]
    # Equality of the two dictionaries of fibers, without relying on counts.
    for sign,length,rep,threshold in [(-1,676,q12,3),(1,191,q12,3),(1,676,q256,5)]:
        bykey,byrev={},{}
        tangent,unlabeled={},{}
        sample=[]
        for z,w,out in data:
            v=results[sign,out[int(sign>0)]][:length]
            t=words.index(w)
            c=(2,1,1,2)[t]
            k=rep(z)
            labeled=(w,k)
            free=(w if k<threshold else c,k)
            assert bykey.setdefault(labeled,v)==v
            assert tangent.setdefault(v,labeled)==labeled
            u=min(v,flip(v))
            assert byrev.setdefault(free,u)==u
            assert unlabeled.setdefault(u,free)==free
            if t==0 and z in (5,6):
                sample.append(v)
        print('sign',sign,'cut',3698+length,'tangent',len(tangent),
              'either orientation',len(unlabeled))
        if rep is q256:
            a,b=sample
            assert a[:191]==b[:191] and a[191]==2 and b[191]==0
            assert a[135]==b[135]==1
            print('first split of 5 and 6 zeros',3698+191,a[191],b[191])

if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(5) as pool, open(sys.argv[1]) as f:
        lines=f.readlines()
        assert lines.pop().strip()=='fixed 967'
        data=list(pool.imap(check,lines,chunksize=12))
        keys={(s,v) for z,w,k in data for s,v in zip((-1,1),k)}
        print('inputs to stabilizer reduction',len(keys))
        results=dict(pool.imap(canonical,sorted(keys),chunksize=4))
    analyze(data,results)
