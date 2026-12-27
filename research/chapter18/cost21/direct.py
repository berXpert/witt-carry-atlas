"""Check realizable post-sparse differences from the original words."""
from runpy import run_path
import sys
load=run_path('../prefix/ties.py')['load']
pairs=[
    ('1111121212212','1112121211212'),
    ('1111121221122','1221111212212'),
    ('1222111112211','1221122211111'),
]
words=sum((list(p) for p in pairs),[])+['1111211221121']
jobs={w:3861 for w in words}
jobs.update({w+str(i):3861 for w in words for i in [1,2]})
rows=dict(load(sys.argv[1],jobs))

def terms(v):
    return [(k,x)for k,x in enumerate(v) if x][:2]

def one(w):
    # Digit p=2, sign unchanged, h=1.
    A,B=rows[w]
    L=rows[w+'2'][0][2916:]
    P=[(x-y)%3 for x,y in zip(L,B[2916:])]
    C=[]
    for i in range(289):
        val=A[1458]*L[486+i]
        if i%3==0:
            val+=L[486+i//3]+P[486+i//3]
        if not i:
            val-=A[1458]
        C.append(val%3)
    return terms(C)

for a,b in pairs:
    diff=min(i-start for start,x,y in zip((1458,2916),rows[a],rows[b])
             for i,(l,r) in enumerate(zip(x,y)) if l!=r)
    print(a,b,'first difference',diff)
    assert diff>=729
    for w in (a,b):
        i=rows[w][1][2916]
        print(w,'delayed',i,terms(rows[w+str(i)][0][2916:]))
        if (a,b)==pairs[2]:
            print(w,'one',one(w))
print(words[-1],'longest',terms(rows[words[-1]+'2'][0][2916:]))
