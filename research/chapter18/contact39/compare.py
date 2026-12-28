import sys
sys.path.insert(0,'../contact38')
from precision import read
from abstract import law
from collections import defaultdict,Counter

def tests(groups):
    for (b,s,a,c,p,q),table in groups.items():
        hits=tuple(law(b,a,c,p,q,3-s,j) for j in (1,2))
        for H,w in table.items():
            k=next((i for i,c in enumerate(H) if i%3 and c),324)
            head=H[k] if k<324 else 0
            yield (b,s,k+2268,head),H,w,hits

if __name__=='__main__':
    groups=read(sys.argv[1])
    for tangent in (True,False):
        for signed in (False,True):
            D=defaultdict(set);F=defaultdict(set);L=defaultdict(set)
            for (b,s,k,c),H,w,hits in tests(groups):
                key=(b,s,k,c if tangent or not k%2 else 0)
                v=hits if signed else tuple(h[0] for h in hits)
                D[key].add(v)
                F[key,H[0]].add(v)
                L[key,H[0] or H[108]].add(v)
            print(tangent,signed,Counter(map(len,D.values())),Counter(map(len,F.values())),Counter(map(len,L.values())))
