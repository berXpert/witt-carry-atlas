"""Verify sharp linear costs on the two sixteen-digit windows."""
from itertools import combinations
from predict import family

A={w:s for w,g,s in family(10,16)}
for K,checks in [
    (8892, [('102210011012','120120100122','212201120120'),
            ('010012022121','001201112200','102121121202','011020102211')]),
    (8910, [('11211122210','12200220211'),
            ('01112120222','22212120112','20102100101','21001010001')])
]:
    edges=[line.split() for line in open('pred16-'+str(K))]
    S=sorted({int(i) for _,_,t in edges for i in t.split(',')})
    axes=sorted({int(t) for _,_,t in edges if ',' not in t})
    V=set()
    for u,v,t in edges:
        z=tuple((A[u][i]-A[v][i])%3 for i in S)
        assert [i for i,x in zip(S,z) if x]==list(map(int,t.split(',')))
        V.add(min(z,tuple(-x%3 for x in z)))
    print(K,'columns',*S)
    print('directions',len(V),'singleton axes',*axes)
    pairs=[]
    for a,b in combinations(axes,2):
        if sum({i for i,x in zip(S,z) if x}=={a,b} for z in V)==2:
            pairs.append((a,b))
    print('both signs',pairs)
    assert (8748,8892) in pairs
    if K==8892:assert len(axes)==4 and len(pairs)==6
    for r,rows in enumerate([['1'*len(S)]]+checks,1):
        assert all(len(row)==len(S) for row in rows)
        def distance(z):
            extra=sum(sum(int(x)*y for x,y in zip(row,z))%3!=0 for row in rows)
            return sum(x!=0 for x in z)+extra
        m=min(map(distance,V))
        print('losses checks minimum',r,len(rows),m)
        assert m==r+1

for K in (8892,8910):
    seen={}
    for w,z in A.items():
        row=z[:K+1]
        if row in seen:
            print('identity collision',K,seen[row],w)
            break
        seen[row]=w
    else:
        print('identity recovered',K,len(seen))
