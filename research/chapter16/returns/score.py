"""One trial per representative, both orientations required."""
from collections import Counter
from hashlib import sha256
from math import prod,log2
from pathlib import Path
import sys
from forecast import neg,forecast,ROOTS

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'zerocost'))
from census import cuts


def read():
    frozen=(here/'frozen.txt').read_bytes()
    assert sha256(frozen).hexdigest()=='e381616099110d2c10933a8a6d20880c191cea8bed915c928fef5a36194d83bd'
    assert frozen==''.join(f'{w} {v} {b}\n' for w,v,b in forecast()).encode()
    rows={}
    for line in (here/'panel.txt').read_text().splitlines():
        w,d,e,p,q=line.split()
        assert len(w) in (15,17) and w not in rows
        d,e,p,q=map(int,(d,e,p,q))
        assert 0<min(d,e,p,q)<=max(d,e,p,q)<60000
        assert (e==2*d)==(p!=q) and min(p,q)==min(e,2*d)
        rows[w]=p,q
    assert len(rows)==1440
    return rows


def status(rows,w):
    p,q=rows[w]
    P,Q=rows[neg(w)]
    if p==q and P==Q:return 'off'
    return 'equal' if (p,q)==(Q,P) else 'failed'


def cm(c):
    return ' '.join(str(c[a,b]) for a,b in [(1,1),(1,0),(0,1),(0,0)])


def cost(yes):
    return f'{log2(prod(cuts(yes,4))):.5f}'


def report():
    rows=read()
    allstats=Counter()
    for root in ROOTS:
        suffixes=[(w,v,b) for w,v,b in forecast() if w.startswith(root)]
        assert len(suffixes)==81
        pred,base,actual=set(),set(),set()
        trial,old=Counter(),Counter()
        for w,v,b in suffixes:
            hit=int(status(rows,w)=='failed')
            mid=status(rows,w[:15])
            group='zero' if '0' in root else 'unit'
            trial[v,hit]+=1
            old[b,hit]+=1
            for tag in (group,'all'):
                for stage in (mid,'all'):
                    for model,value in [('new',v),('old',b)]:
                        allstats[tag,stage,model,value,hit]+=1
            if hit:actual.add(w[-4:])
            if v:pred.add(w[-4:])
            if b:base.add(w[-4:])
        print(root,cm(trial),'|',cm(old),'|',cost(pred),cost(base),cost(actual))
        print(' false alerts',*sorted(pred-actual))
        print(' missed',*sorted(actual-pred))
        print(' hits',*sorted(actual & pred))
    for tag in ('zero','unit','all'):
        for stage in ('failed','equal','off','all'):
            for model in ('new','old'):
                c={(a,b):allstats[tag,stage,model,a,b] for a in (0,1) for b in (0,1)}
                print(tag,stage,model,cm(c))


if __name__=='__main__':
    report()
