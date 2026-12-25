"""Compare all 2520 frozen classifications with the direct sampler."""
from collections import Counter
from branches import forecasts,neg
from pathlib import Path
import sys

def load(path):
    rows={}
    for line in Path(path).read_text().splitlines():
        w,*vs=line.split()
        assert w not in rows
        rows[w]=tuple(map(int,vs))
    assert len(rows)==5040
    return rows

def score(t):
    groups=Counter()
    for w,k,x,y,X,Y in forecasts():
        d,e,p,q=t[w]
        D,E,P,Q=t[neg(w)]
        assert (p!=q)==(e==2*d) and (P!=Q)==(E==2*D)
        fail=(p!=q or P!=Q) and (p,q)!=(Q,P)
        alert=(x,y)!=(X,Y)
        status=('T' if fail==alert else 'F')+('P' if alert else 'N')
        tied=(p!=q,P!=Q)
        ok=tied==(bool(x),bool(X))
        exact=ok and (not x or (sorted((p,q))==[x,y] and sorted((P,Q))==[X,Y]))
        known=w.startswith('12220220') and k=='0a'
        for group in ('all',k,'known' if known else 'other'):
            groups[group,status]+=1
            groups[group,'tie']+=int(ok)
            groups[group,'match']+=int(exact)
            groups[group,'actualTies']+=int(any(tied))
        if not exact or alert!=fail:print(w,k,status,x,y,X,Y,'vs',p,q,P,Q)
    for g in ['all','known','other','0','a','b','00','0a','0b','a0','aa','ab','b0','ba','bb']:
        print('summary',g,*(groups[g,c] for c in ['TP','FP','FN','TN','tie','actualTies','match']))
if __name__=='__main__':score(load(sys.argv[1]))
