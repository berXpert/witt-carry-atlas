"""Number of fixed raw slots needed to identify silence on the equal-sign image."""
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import sys
import numpy as np

from readings import rref


def fit(X,t,d):
    # Inconsistency is a pivot in the augmented column.
    cols = []
    for degree in range(d+1):
        for e in combinations_with_replacement(range(len(X)),degree):
            if any(e.count(i)>2 for i in e):
                continue
            col = np.ones(len(t),dtype=np.int32)
            for i in e:
                col = col*X[i]%3
            cols.append(col)
    mat = np.column_stack(cols)
    rows = rref(np.column_stack([mat,t]))
    if not rows[-1,:-1].any():
        return False
    # Set all free coordinates to zero and verify the resulting polynomial.
    coefficients = np.zeros(len(cols),dtype=np.int32)
    for row in rows:
        coefficients[np.flatnonzero(row)[0]] = row[-1]
    assert np.array_equal(mat @ coefficients % 3,t)
    return True


def check(path):
    normalized = {}
    images = {"1":set(),"2":set()}
    for w,x,s,p,h in map(str.split,path.read_text().splitlines()):
        if x!=s:
            continue
        assert p[-1]=='0'
        q = tuple(int(x)*int(c)%3 for c in p[:-1])
        images[x].add(q)
        assert normalized.setdefault(q,int(h))==int(h)
    assert images["1"]==images["2"] and len(normalized)==275
    X = np.array(sorted(normalized),dtype=np.int32).T
    t = np.array([normalized[p]==10962 for p in sorted(normalized)],dtype=np.int32)
    assert sum(t)==1
    silent = X[:,t==1]
    positions = range(11)
    for n in range(1,5):
        good = [ix for ix in combinations(positions,n)
                if np.count_nonzero(np.all(X[list(ix)]==silent[list(ix)],axis=0))==1]
        print('size',n,'separating',len(good))
        assert len(good)==(9 if n==4 else 0)
    for ix in good:
        cost = next(d for d in range(3,9) if fit(X[list(ix)],t,d))
        assert cost>=5
        print('slots',*(i+1 for i in ix),'degree',cost)
    assert fit(X[[6,7,8,9]],t,5)
    assert fit(X[[0,6,7,8,9]],t,4)
    print("quartic slots 1 7 8 9 10")
    assert not fit(X,t,2)
    for i in positions:
        available = np.delete(X,i,axis=0)
        ok = fit(available,t,3)
        assert ok==(i==10)
        print('omit',i+1,'cubic',ok)


if __name__=='__main__':
    check(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('ghost')/'rows.txt')
