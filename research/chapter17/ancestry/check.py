"""Run with the atlas1 ... atlas12 directory and the witnesses.tsv file."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

def words(k):
    for start in ('120','210'):
        for units in product('12',repeat=1+2*k):
            yield start+''.join(units)

def predict(w):
    assert w[:3] in ('120','210') and '0' not in w[3:] and len(w)%2==0
    d=8*3**((len(w)-4)//2)
    b=(int(w[3])-sum(map(int,w[4::2])))%3
    return d, (2*d if b else 9*d//4), *(9*d//4 if b==j else 2*d for j in (1,2))

def windows(w,atlas):
    t=[9,21,27]
    for j in range(len(w)):
        t.append(9*t[j])
    z=[3**(j+1) for j in range(len(t))]
    W=list(map(min,t,z))
    for i,s in enumerate(w):
        d=atlas[i][int(w[:i],3)][0] if i else 1
        W=[min(a,b*d) for a,b in zip(W[1:],z if s=='0' else t)]
    return W

root=Path(sys.argv[1])
A=[None]
for n in range(1,13):
    with (root/f'atlas{n}').open() as f:
        A.append([tuple(map(int,row.split())) for row in f])
    assert len(A[n])==3**n

for s in words(0):
    W=windows(s,A)
    assert W==[36,84,108]
    print('seed',s,'windows',*W,'orders',*A[4][int(s,3)])

print('n d family tied untied gap all-at-d tied-at-d gaps-at-d')
for k in range(5):
    n=4+2*k
    d=8*3**k
    family=list(words(k))
    for w in family:
        assert A[n][int(w,3)]==predict(w)
    t=sum(p!=q for _,_,p,q in map(predict,family))
    if k:
        assert t==4*len(old)-2*old_t
    old,old_t=family,t
    gaps=Counter(abs(p-q) for a,e,p,q in A[n] if a==d)
    print(n,d,len(family),t,len(family)-t,d//4,sum(gaps.values()),sum(gaps.values())-gaps[0],*sorted(gaps))

pairs=[row.split() for row in Path(sys.argv[2]).read_text().splitlines()[1:]]
assert len(pairs)==78
seen=set()
counts=Counter()
for x,y,a,b,delta in pairs:
    assert x[:4]==y[:4]
    for w,orders in ((x,a),(y,b)):
        seen.add(w)
        u=A[12][int(w,3)]
        assert u==predict(w) and u[2:]==tuple(map(int,orders.split(',')))
        assert A[11][int(w[:-1],3)][0]==(432 if u[2]!=u[3] else 486)
    def flag(w,n):
        _,_,p,q=A[n][int(w[:n],3)]
        return p!=q
    counts.update(n for n in range(4,13,2) if flag(x,n)!=flag(y,n))
assert counts[12]==78 and len(seen)==80
print('pairs',len(pairs),'distinct endpoints',len(seen))
print('opposite flags at lengths 4 6 8 10 12:',*(counts[n] for n in range(4,13,2)))
print('distinct endpoints by length-11 order:',*sorted(Counter(A[11][int(w[:-1],3)][0] for w in seen).items()))
