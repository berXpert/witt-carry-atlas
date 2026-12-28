"""Recover the old gate from its matching extension on arbitrary sparse inputs."""
from runpy import run_path
rows=run_path('../cost30/recurrence.py')['rows']

def rank(a):
    pivots={}
    for row in a:
        v=list(row)
        for j in range(len(v)):
            if v[j]%3:
                if j not in pivots:
                    pivots[j]=[x*v[j]%3 for x in v]
                    break
                v=[(x-v[j]*y)%3 for x,y in zip(v,pivots[j])]
    return len(pivots)

pts=[[0]*12]+[[int(i==j) for i in range(12)] for j in range(12)]
for l in (1,2):
    for g in (1,2):
        vectors=list(zip(*(rows(l,g,x) for x in pts)))
        r=rank(vectors[:5]),rank(vectors[5:10]),rank(vectors)
        print(l,g,r)
        assert r==(5,5,5)
