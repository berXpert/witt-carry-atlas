"""Return growth inside reduced ratios of bounded degree."""
from collections import Counter
import sys
sys.path.insert(0,'../contact45')
from returns import edges,silent

def component(cap):
    start=((0,),(1,))
    sets=[]
    for inv in [False,True]:
        todo=[start]
        seen={start,silent(1),silent(2)}
        for u in todo:
            for v in edges(u,inv):
                if max(map(len,v))<=cap+1 and v not in seen:
                    seen.add(v)
                    todo.append(v)
        sets.append(set(todo))
    ids={w:i for i,w in enumerate(sorted(sets[0]&sets[1]))}
    return [[ids[v] for v in edges(w,False) if v in ids] for w in ids]

for cap in range(6):
    A=component(cap)
    v=[1]*len(A)
    for i in range(128):
        u=v
        v=[sum(u[j] for j in row) for row in A]
    print(cap,len(A),min(10**7*y//x for x,y in zip(u,v)),max(-(-10**7*y//x) for x,y in zip(u,v)),flush=True)
