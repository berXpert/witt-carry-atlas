"""Exhaust the quadratic triples. Requires NumPy, plus verify.py and the two inputs."""
from itertools import combinations_with_replacement, product
from collections import Counter
import numpy as np
from verify import rows,dirs,ROOT

def mono(x):
    return list(x)+[a*b for a,b in combinations_with_replacement(x,2)]
A=np.array([np.subtract(mono(x),mono(y)) for _,_,x,y,_ in rows],dtype=np.int32)
d=np.array([w for *_,w in rows])
# First select the linear coefficients compatible with each quadratic part.
L=np.array(list(product(range(3),repeat=4)),dtype=np.int32)
Q=np.array(list(product(range(3),repeat=10)),dtype=np.int32)
E=L@A[d==1,:4].T
F=Q@A[d==1,4:].T
pool=[]
for start in range(0,len(Q),512):
    i,j=np.nonzero(((F[start:start+512,None,:]+E)%3!=0).all(axis=2))
    pool.append(np.hstack((L[j],Q[i+start])))
C=np.vstack(pool)
assert len(C)==8640
C=C[C[np.arange(len(C)),(C!=0).argmax(axis=1)]==1]
assert len(C)==4320
term=np.count_nonzero(C,axis=1)
hit=C@A.T%3!=0
def bitset(r):return int.from_bytes(np.packbits(r,bitorder='little').tobytes(),'little')
def indices(m):
    while m:
        b=m&-m
        yield b.bit_length()-1
        m-=b
full=(1<<len(C))-1
def cover(w):
    m=[bitset(r) for r in hit[:,d==w].T]
    out=[]
    for r in hit[:,d==w]:
        v=full
        for i in np.flatnonzero(~r):v&=m[i]
        out.append(v)
    return out
adj=cover(2)
m3=[bitset(r) for r in hit[:,d==3].T]
miss3=[bitset(r) for r in ~hit[:,d==3]]
def triples():
    pairs=0
    for i,neighbors in enumerate(adj):
        for j in indices(neighbors&(-1<<i)):
            pairs+=1
            possible=neighbors&adj[j]&(-1<<j)
            if not possible:continue
            for r in indices(miss3[i]&miss3[j]):
                possible &= m3[r]
                if not possible:break
            for k in indices(possible):yield i,j,k
    assert pairs==664848
    print('Compatible pairs:',pairs)
V=np.fromiter((x for t in triples() for x in t),dtype=np.int32).reshape(-1,3)
assert V.shape==(1546609,3) and np.unique(V).size==540
assert not np.any(np.all(C[np.unique(V)]==[1]*4+[0]*10,axis=1))
print('Normalized candidates, valid triples, participating checks:',len(C),len(V),np.unique(V).size)
# Identify both signs of each split form using its exact base-three coefficient code.
W=3**np.arange(10,dtype=np.int32)
split=np.zeros(len(Q),dtype=bool)
for x,y in combinations_with_replacement(dirs(4),2):
    z=np.array([x[i]*y[j]+(i!=j)*x[j]*y[i] for i,j in combinations_with_replacement(range(4),2)])
    split[z%3@W]=split[(-z)%3@W]=True
assert split.sum()==1640 and not split[0]
D=np.array(dirs(3),dtype=np.int32)
# Any subset of the 13 projective points whose span has dimension <=2
# is contained in the kernel of a nonzero linear functional.
rank=np.full(8192,3,dtype=np.int8)
for f in D:
    plane=sum(1<<int(k) for k in np.flatnonzero(D@f%3==0))
    rank[np.arange(8192)&plane==np.arange(8192)]=2
rank[2**np.arange(13)]=1
rank[0]=0
def classify(v):
    B=C[v,4:]
    mask=np.zeros(len(v),dtype=np.int32)
    for k,p in enumerate(D):
        code=(p@B%3)@W
        assert np.all(code!=0), 'dependent quadratic parts'
        mask |= split[code].astype(np.int32)<<k
    return rank[mask]
R=np.concatenate([classify(v) for v in np.array_split(V,32)])
T=term[V].sum(axis=1)
assert min(T)==19
assert Counter(R.tolist())=={0:809061,1:584798,2:140963,3:11787}
out=['split_span_rank\t'+'\t'.join(map(str,range(19,43)))]
for r in range(4):
    bins=Counter(T[R==r].tolist())
    print('Split rank, total, 19-term count:',r,int((R==r).sum()),bins[19])
    out.append(str(r)+'\t'+'\t'.join(str(bins[t]) for t in range(19,43)))
assert '\n'.join(out)+'\n'==(ROOT/'quadratic-counts.tsv').read_text()
out=['h1\th2\th3']
for triple in V[(R==3)&(T==19)]:
    out.append('\t'.join(''.join(map(str,C[i])) for i in triple))
assert len(out)==20
assert '\n'.join(out)+'\n'==(ROOT/'optimal19.tsv').read_text()
print('All quadratic triples have independent quadratic parts. PASS')

# Exact formal cost on all term minimizers. For rank <3, adjoin
# a split generator S outside B. Other product lines have representatives
# in B or S+B. Subtract S from the latter to get directions back in B.
P=np.array(list(product(range(3),repeat=3)),dtype=np.int32)
codes=np.flatnonzero(split)
S=(codes[:,None]//W)%3
S=S[codes<((-S)%3)@W]
assert S.shape==(820,10)
def formal_cost(B,r):
    if r==3:return 3
    b=P@B%3
    z=b@W
    outside=~np.isin(S@W,z)
    valid=split[((S[outside,None,:]+b)%3)@W] | split[z]
    # Choose a product outside the span. The available directions in B
    # must avoid containment in each of the thirteen
    # linear hyperplanes (one per projective normal).
    spans=np.all(valid.astype(np.int32)@((P@D.T)%3!=0)>0,axis=1)
    if spans.any():return 4
    # A common five-product construction for every remaining case.
    # c^2, d^2, (a+b)d, b(b+d), ac
    G=np.eye(10,dtype=np.int32)
    basis=np.stack((G[7],G[9],G[3]+G[6],G[4]+G[6],G[2]))
    assert split[basis@W].all()
    comb=np.array(list(product(range(3),repeat=5)),dtype=np.int32)
    assert np.isin(B@W,(comb@basis%3)@W).all()
    return 5
costs=['h1\th2\th3\tsplit_span_rank\tformal_cost']
stats=Counter()
for t,r in zip(V[T==19],R[T==19]):
    c=formal_cost(C[t,4:],r)
    stats[c]+=1
    costs.append('\t'.join([''.join(map(str,C[i])) for i in t]+[str(r),str(c)]))
assert stats=={3:19,4:131,5:4}
assert '\n'.join(costs)+'\n'==(ROOT/'formal19.tsv').read_text()
print('Formal costs at 19 terms:',dict(sorted(stats.items())))
