from itertools import combinations
from pathlib import Path
import sys,subprocess
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'alternative'))
from atlas_wire import responses,dense_rank
for n in [2,3,4]:
    A=responses(n).T.astype('int16')
    Y=[tuple(map(int,l.split()))[2:] for l in (Path(sys.argv[1])/f'atlas{n}').read_text().splitlines()]
    for name,f in [('tie',lambda p,q:p!=q),('sign',lambda p,q:(p>q)-(p<q)),('ordered',lambda p,q:(p,q)),('word',None)]:
        labels=[f(*y) for y in Y] if f else range(len(Y))
        pairs=[(i,j) for i,j in combinations(range(len(Y)),2) if labels[i]!=labels[j]]
        for d in [1,2]:
            masks=sorted(set(bytes(48+(A[i]!=A[j]).astype('u1')) for i,j in pairs),key=lambda x:(x.count(49),x))
            data=b''.join(str(d).encode()+b' '+x+b'\n' for x in masks)
            # A tie lower bound applies to every finer target. Verify the Chapter 15 upper witness.
            if n==4 and d==2 and name in ("ordered","word"):
                cols=[158,160,208,211,225,232]
            else:
                cols=sorted(int(x) for x in subprocess.check_output([sys.argv[2]],input=data).split())
            B=A[:,cols]
            assert min(sum(B[i]!=B[j]) for i,j in pairs)==d
            ranks=[dense_rank(B.reshape(3**k,-1)) for k in range(1,n+1)]
            print(n,name,d,cols,len(set(map(tuple,B))),ranks,flush=True)
