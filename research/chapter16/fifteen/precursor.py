"""Test the two precursor comparisons and then scan the full short windows."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path
import os
import subprocess
import sys

sys.path.insert(0, str(Path('research/chapter16/census13').resolve()))
from check import load, window
from flags import word


def run(batch):
    n, cap, mode, rows = batch
    data = ''.join(f'{i} {m} {b}\n' for i,m,b in rows)
    out = subprocess.check_output([sys.argv[2], str(n), str(cap), str(mode)], input=data, text=True)
    result = {}
    for line in out.splitlines():
        i,j = map(int, line.split())
        result[n,i] = j
    assert set(result) == {(n,i) for i,m,b in rows}
    return result


def compare(pool, A, n):
    jobs = defaultdict(list)
    targets = {}
    for i, (x,h,_,_) in enumerate(A[n]):
        if i%3 and 3*h == 5*x:
            kind=1
            assert 2*window(A,n,i,0) >= 9*x
        elif i%3 == 0 and i//3%3 and x == A[n-1][i//3][0] == A[n-1][i//3][1]:
            kind=2
            assert h==3*x and window(A,n-1,i//3,1) >= 4*x
        else:
            continue
        assert window(A,n,i,1) >= 7*x and window(A,n,i,2) >= 12*x
        stem = (n,i) if kind==1 else (n-1,i//3)
        targets[i] = kind,x,stem
        jobs[stem[0],64*((2*x+63)//64),2].append((stem[1],x,kind))
        if n <= 11:
            for p in (1,2):
                index = 81*i+9*p+4*(3-p)
                jobs[n+4,64*((18*x+63)//64),0].append((index,6*x,3-p))
    tasks = [(k,c,m,rows[j:j+96]) for (k,c,m),rows in sorted(jobs.items(), key=lambda v:-v[0][1])
             for j in range(0,len(rows),96)]
    data={}
    for d in pool.map(run,tasks):
        assert not data.keys() & d.keys()
        data.update(d)
    counts=Counter()
    for i,(kind,x,stem) in targets.items():
        j=data[stem]
        assert 0<=j<x, (n,i,kind,x,j)
        counts[kind,j>0]+=1
        if n <= 11:
            for p in (1,2):
                index=81*i+9*p+4*(3-p)
                assert data[n+4,index] == j, (n,i,kind,x,j,data[n+4,index])
    best=max(Fraction(data[t],x) for kind,x,t in targets.values())
    least=min(i for i,(kind,x,t) in targets.items() if data[t]==best*x)
    print(n, *(counts[k,False]+counts[k,True] for k in (1,2)),
          *(counts[k,True] for k in (1,2)), best, word(n,least),
          2*len(targets) if n<=11 else '-', flush=True)


if __name__ == '__main__':
    if not __debug__ or len(sys.argv)!=3:
        raise SystemExit('Use python3 precursor.py ATLAS_DIRECTORY BINARY with assertions')
    A=load(Path(sys.argv[1]),13)
    print('length R Z R-match Z-match max-shift/x first full-tests')
    with ThreadPoolExecutor(int(os.getenv('JOBS','4'))) as pool:
        for n in range(5,14):
            compare(pool,A,n)
