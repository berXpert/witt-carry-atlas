"""Check the modular interval cover separately from the greedy optimizer."""
from collections import defaultdict

def cover(M):
    assert M>=54
    R=5
    while 2*3**(4*R-1)<=M:R*=5
    L=4*R//5
    powers={3**j%R:3**j for j in range(L)}
    assert set(powers)=={j for j in range(R) if j%5}
    groups=defaultdict(list)
    for t in range(M,2*M):
        d=powers[(t-int(t%5==0))%R]
        assert d<=M//2 and (t-d)%R in (0,1)
        groups[t-d].append(d)
    for a,g in groups.items():
        assert a>=M//2 and len(set(g))==len(g)
    assert len(groups)<=2*((2*M+R-1)//R)
    print('interval',M,2*M-1,'modulus',R,'anchors',len(groups),'max slots',max(map(len,groups.values())))

for M in (64,128,256,512):cover(M)
