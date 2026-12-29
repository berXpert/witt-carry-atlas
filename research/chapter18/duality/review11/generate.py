import sys
sys.path[:0]=['../review10','../orbit9']
from verify import scan,canon,silent,q256,Pool,np
if __name__=='__main__':
    lines=open(sys.argv[1]).readlines()
    assert lines.pop().strip()=='fixed 967' and len(lines)==3872
    W=silent(13)
    for k,l in enumerate(lines):
        z,w,a,b=l.split()
        assert (int(z),w)==(k//4,W[k%4]) and len(a)==len(b)==972
    reps=[l for k,l in enumerate(lines) if q256(k//4)==k//4]
    assert len(reps)==1024
    with Pool(4) as pool:
        keys=pool.map(scan,reps,chunksize=8)
        rows=pool.map(canon,[v[:675] for x,y,v in keys],chunksize=8)
    X=np.frombuffer(b''.join(sorted(rows)),dtype=np.uint8).reshape(1024,675)
    assert np.all(X[:,135]==2) and not X[:,1:135:2].any()
    assert all(x+y==3 and y==b[0] for (x,y,v),b in zip(keys,rows))
    np.save(sys.argv[2],X)
