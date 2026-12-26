"""Check exact sorted order pairs, conditional on a positive forecast."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
from extra import rows,neg
from score import status,cm

here=Path(__file__).resolve().parent

def check(extra):
    panel=here/('extra-panel.txt' if extra else 'panel.txt')
    measured={w:tuple(map(int,(p,q))) for w,d,e,p,q in map(str.split,panel.read_text().splitlines())}
    if extra:
        frozen=(here/'extra-frozen.txt').read_bytes()
        assert sha256(frozen).hexdigest()=='e5cd8f48cbee7d0cd9a293292826132d818afd8020276605b60d280ea8e170b3'
        assert frozen==''.join(' '.join(map(str,r))+'\n' for r in rows(True)).encode()
    assert len(measured)==(18 if extra else 8)*180
    stats=Counter()
    bystage=Counter()
    exact=0
    roots=set()
    for w,a,b,c,d in rows(extra):
        s=status(measured,w[:15])
        actual=status(measured,w)=='failed'
        pred=a>0
        stats[pred,actual]+=1
        bystage[s,pred,actual]+=1
        observed=tuple(sorted(measured[w])+sorted(measured[neg(w)]))
        if pred and observed==(a,b,c,d):exact+=1
        if pred!=actual or (pred and observed!=(a,b,c,d)):
            roots.add(w[:13])
            print('exception',w,s,int(actual),a,b,c,d,'|',*observed)
    print('holdout' if extra else 'retrospective',cm(stats),'exact',exact,'exception roots',len(roots))
    for s in ['failed','equal','off']:
        print(s,cm({(a,b):bystage[s,a,b] for a in (0,1) for b in (0,1)}))



def earlier():
    """Retrospective check against the already published complete census."""
    from itertools import product
    from extra import orders
    lines=(here.parent/'predict/results.txt').read_text().splitlines()
    data={l.split()[0]:list(map(int,l.split()[2:])) for l in lines if l.startswith('1')}
    for w,r in data.items():
        if len(w) not in (7,9):continue
        d,D,p,q,P,Q,onset,_=r
        c=Counter()
        for tail in product('012',repeat=4):
            s=''.join(tail)
            t=neg(s) if p<q else s
            a,b=orders(t,d,max(p,q))
            x,y=orders(t,D,max(P,Q))
            actual=data.get(w+s)
            c[bool(a),bool(actual)]+=1
            assert bool(actual)==bool(a)
            if actual:
                assert sorted(actual[2:4])+sorted(actual[4:6])==[a,b,x,y]
        print('earlier',w,onset,cm(c))


if __name__=='__main__':
    check(False)
    check(True)
    earlier()
