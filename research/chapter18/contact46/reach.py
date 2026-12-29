import sys
sys.path.insert(0,'../contact45')
from returns import edges,silent

root=((0,),(1,))
for inv in (False,True):
    targets=set(edges(silent(1),inv))
    T={root:''}
    for n in range(12):
        N={}
        for R,w in T.items():
            for t,pq in zip(edges(R,inv),('11','12','21','22')):
                if t in (silent(1),silent(2)):continue
                if t in targets:
                    print(inv,t,w+pq,flush=True)
                    targets.remove(t)
                N.setdefault(t,w+pq)
        if not targets:break
        T=N
    assert not targets
