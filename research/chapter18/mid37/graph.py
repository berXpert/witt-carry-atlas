"""Projective checks at x = 1 and -1 for the survival matrices."""
from itertools import product
from lines import add, step
vectors=((1,0),(1,1),(1,2),(0,1))
def move(u,p,e,x):
    a,b=vectors[u]
    b=(b+p*a)%3
    a=((1+p*x)*a+e*x*b)%3
    return b*a%3 if a else 3 if b else None

def edges(joint):
    for z,i,j in product(range(3),range(4),range(4) if joint else [0]):
        for p in (1,2):
            t=(z-p)%3
            e=int(bool(t))
            a,b=move(i,p,e,1),move(j,p,e,-1)
            if a is not None and (not joint or b is not None):
                yield (z,i,j),p,(t,a,b if joint else 0)

both=list(edges(True))
for r in range(48):
    states={u for u,_,_ in both}&{v for _,_,v in both}
    both=[e for e in both if e[0] in states and e[2] in states]
assert len(states)==len(both)==6
for u,p,v in both:print('edge',u,p,v)
for z,w in ((0,'1221'),(1,'21')):
    A,B,C,D=(1,),(),(),(1,)
    for p in map(int,w):
        z=(z-p)%3
        A,C=step(A,C,p,z)
        B,D=step(B,D,p,z)
    print('trace',w,add(A,D))
weights=(665,607,797,572,841,394,760,697,832,492,921,627)
sums=[0]*12
for (z,i,_),p,(t,a,_) in edges(False):
    sums[4*z+i]+=weights[4*t+a]
assert all(20*a<=31*b for a,b in zip(sums,weights))
print('weighted successors',*sums)
