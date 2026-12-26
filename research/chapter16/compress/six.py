"""Independent dense rank and collision checks on ternary regular polygons."""
from audit import *
from atlas_wire import dense_rank
import hashlib
for m in (4,5,6):
    W=table(3,m)
    digest=hashlib.sha256(W.astype(np.uint8).tobytes()).hexdigest()
    print('m, reference digest',m,digest,flush=True)
    k=(m+1)//2
    cuts=[slices(W,3,m,[(i+j)%m for j in range(k)]) for i in range(m)]
    def visible(a,b):
        return [dense_rank(X[a:b+1].reshape(-1,3**k)) for X in cuts]
    target=3**k
    best=[d for d in range(W.shape[1]) if all(dense_rank(X[d])==target for X in cuts)]
    print('single',best)
    for b in range(2,100):
        if min(visible(2,b))==target:
            print('fixed end K',b,'ranks before',visible(2,b-1))
            break
    # Search by width and reject collisions before computing any ranks.
    word=False
    for width in range(m,100):
        valid=[]
        joint=[]
        for a in range(W.shape[1]-width+1):
            if len(set(map(bytes,W[:,a:a+width].astype(np.uint8))))!=len(W):continue
            valid.append(a)
            if min(visible(a,a+width-1))==target:joint.append(a)
        if valid and not word:
            print('word width, starts',width,valid)
            word=True
        if joint:
            print('joint width, starts',width,joint,flush=True)
            break
    else:raise AssertionError
