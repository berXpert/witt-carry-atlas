from collections import Counter
from itertools import product
import sys
from pathlib import Path
neg=lambda w:w.translate(str.maketrans('12','21'))
def load(folder,n):
    with open(Path(folder)/('atlas'+str(n))) as f:
        for digits,line in zip(product("012",repeat=n),f,strict=True):
            yield ''.join(digits),tuple(map(int,line.split()))
def summarize(folder,n):
    t=dict(load(folder,n))
    ties={w for w,(d,e,p,m) in t.items() if e==2*d}
    assert all((p!=m)==(w in ties) and min(p,m)==min(2*d,e)
               for w,(d,e,p,m) in t.items())
    bad=sorted({min(w,neg(w)) for w in ties if t[w][2:]!=t[neg(w)][2:][::-1]})
    print('length',n,'words',len(t),'ties',len(ties),'bad pairs',len(bad))
    for i in (0,1):
        diff=Counter(w[:3] for w in t if w<neg(w) and t[w][i]!=t[neg(w)][i])
        print('de'[i],sum(diff.values()),sorted(diff.items()))
    print('prefixes',sorted(Counter(w[:3] for w in bad).items()))
    print('absolute gaps',sorted(Counter(abs(max(t[w][2:])-max(t[neg(w)][2:])) for w in bad).items()))
    print('both tied',sum(w in ties and neg(w) in ties for w in bad))
    for w in bad: print(w,*t[w],*t[neg(w)])
if __name__=='__main__':
    for n in range(1,int(sys.argv[2])+1):
        summarize(sys.argv[1],n)
