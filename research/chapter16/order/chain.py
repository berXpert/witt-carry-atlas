"""Can a single degree order optimize each reading count?"""
from pathlib import Path
import sys,itertools
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'capacity'))
from check import packed,profiles
def data(m):
    W=packed(m)
    C={i:sum(v<<k for k,v in enumerate(c)) for i,c in enumerate(zip(*W)) if min(c)!=max(c)}
    P=set(2**(m+1)-2**i-(m+1-i) for i in range(1,m+1))
    opt=min(profiles(m,C,P)[-1])
    D=[d for d in C if min(profiles(m,C,P|{d})[-1])==opt]
    T=[sum(w[d]<<d for d in D) for w in W]
    masks=set(x^y for x,y in itertools.combinations(T,2))
    return P,D,masks
if __name__=='__main__':
 for m in [4,5,6]:
    P,D,M=data(m)
    print(m,sorted(P),len(D))
    Pmask=sum(1<<d for d in P)
    print('pool',D)
    print('necessary',min(x.bit_count() for x in M))
    with open(str(Path(sys.argv[1])/str(m)),'w') as f:
        print(len(D),len(M),file=f)
        print(*D,file=f)
        print(*(int(d in P) for d in D),file=f)
        for x in sorted(M):print(*(x>>d&1 for d in D),file=f)
