"""From complete rows to fixed readings and the ternary search instance."""
import json
from itertools import combinations
from pathlib import Path
from collections import defaultdict
import sys
import numpy as np
sys.path.insert(0,'k5')
from lookup import measure,store

here = Path(__file__).resolve().parent
Acols = [216,234,240,*range(242,255)]
Bcols = [378,396,402,405,408,411,414]
columns = [43,79,5,54,16,19,74,58,16,49,0,0,31,57,29,7,28,74,71,5,31,51,45]


def observe(A,B):
    """Use just the ratio slots and the four linear forms."""
    x = int(A[162])
    r = [-int(B[324])%3]
    for i in range(1,5):
        y = x**i*int(B[405-81//3**i])
        r.append((y-sum(x**(j+1)*int(A[243-81//3**j])*r[i-j]
                        for j in range(1,i+1)))%3)
    v = [int(A[i]) for i in Acols]+[int(B[i]) for i in Bcols]
    forms = [sum((c//3**j%3)*a for c,a in zip(columns,v))%3 for j in range(4)]
    return ''.join(map(str,[x,*r,*forms]))


def coordinates(D):
    B = np.loadtxt(here/'basis.txt',dtype=np.int16)
    T = np.column_stack((B,np.eye(23,dtype=np.int16)))
    for i in range(23):
        j = i+np.flatnonzero(T[i:,i])[0]
        T[[i,j]] = T[[j,i]]
        T[i] = T[i]*T[i,i]%3
        a = T[:,i].copy()
        a[i] = 0
        T = (T-a[:,None]*T[i])%3
    C = D@T[:,23:]%3
    assert np.array_equal(C@B%3,D)
    assert len(C)==3648 and np.count_nonzero(~C[:,3:].any(axis=1))==13
    return C


def run(path,instance,table):
    R = np.fromfile(path,dtype='uint8').reshape(320,512,648)
    groups = defaultdict(dict)
    saved = {}
    for block in R.transpose(1,0,2):
        rows = [a[:93].tobytes()+a[324:417].tobytes() for a in block]
        assert set(rows)==set(rows[:5])
        for row in set(rows):
            A,B = bytes(162)+row[:93],bytes(324)+row[93:]
            old,new = measure(A,B),observe(A,B)
            label = store(old)
            assert old[:6]==new[:6] and saved.setdefault(new,label)==label
            groups[new[:6]][row] = label
    Path(table).write_text(json.dumps(saved,sort_keys=True,indent=1)+'\n')
    print('ratio keys',len(groups),'four-reading keys',len(saved),'labels',len(set(saved.values())))
    diff = [(np.frombuffer(u,np.uint8).astype(np.int16)-np.frombuffer(v,np.uint8))%3
            for g in groups.values() for u,v in combinations(sorted(g),2) if g[u]!=g[v]]
    D = np.array(diff)
    active = np.flatnonzero(D.any(axis=0))
    assert active.tolist()==[i-162 for i in Acols]+[i-324+93 for i in Bcols]
    D = D[:,active]
    D = np.unique(D*D[np.arange(len(D)),D.astype(bool).argmax(1),None]%3,axis=0)
    M = np.array(columns)[:,None]//(3**np.arange(4))%3
    assert (D@M%3).any(axis=1).all()
    print('directions',D.shape,'all separated')
    np.savetxt(instance,coordinates(D),fmt='%d')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    run(*sys.argv[1:])
