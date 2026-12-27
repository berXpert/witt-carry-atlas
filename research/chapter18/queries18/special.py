from functools import lru_cache
from itertools import product

def lower(c,target,group):
    observations=set()
    for v,ps in group.items():
        for i,p in enumerate(sorted(c["clean"](ps))):
            for seq in product(range(3),repeat=4):
                e,y=v,p
                for h,b in zip((1,2,4,8),seq):
                    e=c["step"](e,1134,h,b)
                    y=c["step"](y,324,h,b)
                observations.add((e+y,i+1 if v==target else 0))
    rows=sorted(observations)
    labels=[0]*3
    columns=[[0]*3 for i in range(202)]
    allbits=(1<<len(rows))-1
    for j,(row,label) in enumerate(rows):
        labels[label]|=1<<j
        for i,x in enumerate(row):columns[i][x]|=1<<j
    keys={tuple(sorted(col)):i for i,col in enumerate(columns) if max(col)!=allbits}
    @lru_cache(None)
    def feasible(bits,k):
        if any(bits&t==bits for t in labels):return True
        if not k:return False
        for col in keys:
            if any(bits&t==bits for t in col):continue
            if all(feasible(bits&t,k-1) for t in col):return True
        return False
    print('special',len(rows),len(keys),feasible(allbits,3),flush=True)
    assert not feasible(allbits,3)
