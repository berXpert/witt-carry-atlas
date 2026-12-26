"""Independent distance check using two complementary pairs of residues mod 4."""
import sys,ast
from itertools import groupby,combinations
from pairs import load
rows,Y=load(sys.argv[1])
# Different split: alternating blocks of two, both necessary for exhaustive coverage.
P=set()
packed=[int.from_bytes(r[:756],"little") for r in rows]
for b in (0,2):
    keys=[r[b:756:4]+r[b+1:756:4] for r in rows]
    for _,g in groupby(sorted(range(len(rows)),key=keys.__getitem__),key=keys.__getitem__):
        for i,j in combinations(g,2):
            if (i,j) in P:continue
            v=packed[i]^packed[j]
            if v == 0 or v.bit_length() <= 8 * (((v & -v).bit_length()-1)//8 + 1):
                P.add((i,j))
print('near',len(P))
assert len(P)==1876
data=[(i,j,[d for d,(u,v) in enumerate(zip(rows[i],rows[j]),2) if u!=v]) for i,j in sorted(P)]
for line in open(sys.argv[2]):
    name,mode,n,s=line.split(maxsplit=3)
    if mode!='all':continue
    t=['tie','gap','sign','pair','word'].index(name)
    selected=set(ast.literal_eval(s))
    def dist(L):return sum(d<=757 or d in selected for d in L)
    cross=[L for i,j,L in data if Y[i][t]!=Y[j][t]]
    assert len(cross)==int(n) and min(map(dist,cross))>=2
    print(name,'protected contiguous K',max(L[1] for L in cross),'unresolved pairs',sum(dist(L)==0 for _,_,L in data),'tied',sum(dist(L)==0 and Y[i][0] for i,j,L in data))
    if t==0:print('all singletons',[d for d in range(758,1024) if all(d in L for L in cross)])
