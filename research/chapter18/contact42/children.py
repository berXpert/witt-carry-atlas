"""Replay the negative window one pair farther."""
import sys
sys.path[:0]=['../contact39','../contact40']
import sixteen,fourteen


def sparse(a,b):
    out=[0]*len(a)
    terms=[(j,v) for j,v in enumerate(b) if v]
    for i,c in enumerate(a):
        if c:
            for j,v in terms:
                if i+j>=len(a):break
                out[i+j]+=c*v
    return [v%3 for v in out]


sixteen.mul=fourteen.mul=sparse
for w in ['1211111121222','1211112121222','2122221212111','2122222212111']:
    b=int(w[0])
    for j in (1,2):
        print(w,b,j,sixteen.solve(tuple(map(int,w+str(b)+str(j)))))
