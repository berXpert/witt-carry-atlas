"""RR19. Classify all RR18 inputs and verify the grid parametrization."""
from collections import Counter
from itertools import product
from subprocess import check_output
import sys
from construct import root, grid, F, free, configurations
from complete import tags

# Verify all grid coordinates are linear functions of our raw parameters.
for (x,D,q,y,u),p in grid.items():
    z = y[:1]+((x-q)%3,)+y[1:]+((q+x-u)%3,)
    U = [x,-x,x,0,0,D+z[0],x]+[-v for v in z]
    U[8] += x
    U[11] -= z[0]
    U[14] = u
    V = [x,0,x,0,0,0,-x]+list(z)
    assert tuple(i%3 for i in U+V)==p
print('linear grid parametrization verified on',len(grid),'points')

# RR17 coordinates r,b arise from t1=r+b, t2=r-b.
lookup = {}
for l,r,b in product(F,repeat=3):
    word = (l,l,0,r+b,r-b,0,-r+b,-r-b,-l,-l)
    lookup[''.join(str(i%3) for i in word)] = r,b
assert len(lookup)==27
# Check the six transverse forms on all possible occupied residual points.
for line in (root/'rr8/image/rows.txt').read_text().splitlines():
    key,h,_,_ = line.split()
    if h in ('32808','32814'):
        continue
    p = tuple(map(int,key))
    x,s,w,q,D = p[0],p[15],p[20],p[8],p[5]-p[22]
    assert all(p[i]==0 for i in free if i!=26)
    for r,b in product(F,repeat=2):
        if s!=x and w and p[11]!=(r*x+b*w)%3:
            continue
        assert (p[26]-r*q+2*b*(w+D))%3==0

keys = check_output([sys.executable,'-B',str(root/'rr18/classify.py'),'--keys'],text=True)
counts = Counter()
for key in keys.splitlines():
    tag,k,signs,word,missing = key.split()
    counts[tag,lookup[word],sum(map(int,signs))%3] += 1
assert all(counts[tag,rb,S]==(1134 if S==0 else 1701)
           for tag,rb,S in product(tags,product(F,repeat=2),F))
print('per allocation and transverse class: 1134 supports with S=0, 3402 with S nonzero')

# Recover actual grid line sets independently from the parameter formula.
seen = set()
for (r,b),tag in product(product(F,repeat=2),tags):
    for j,s,c in configurations():
        t = -j*tags.index(tag)%3
        pts = []
        for D,q in [(-j%3,s)]+[(j,(s+i)%3) for i in F if i!=t]:
            y = list(c)
            y[3] = (y[3]+r*q-2*b*D)%3
            p = grid[1,D,q,tuple(y),0]
            pts.append(p)
            assert grid[2,-D%3,-q%3,tuple(-i%3 for i in y),0]==tuple(-i%3 for i in p)
        seen.add(tuple(sorted(pts)))
n = sum(1 for _ in configurations())
assert len(seen)==27*n==118098
print('distinct grid sextets',len(seen),'per residual support',3*n,'per support and allocation',n)
print('joint selections',sum(counts.values())*n)
print('full optimal supports',sum(v*n*(6 if S==0 else 3) for (_,_,S),v in counts.items()))
