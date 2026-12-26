"""Compare projections to each other, the suffix tests and the signed census."""
from pathlib import Path
from itertools import product
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'suffix4'))
from check import beta,candidates,cube,mult,sum_terms

root=Path(sys.argv[1])
from functools import lru_cache
@lru_cache(None)
def eight(b,s):
    a={(1,0):1}
    z={(2,0):b,(0,1):1}
    for i,(p,q) in enumerate(zip(map(int,s[::2]),map(int,s[1::2]))):
        d=4*3**i
        ca=(17,53,161,485)[i]
        cb=ca+3*d
        x=sum_terms(cb,(1,z),(-p,mult(a,a,cb)))
        a3=cube(a)
        a4=mult(a3,a,ca)
        a=sum_terms(ca,(1,a3),(p,a4),(1,mult(a4,a,ca)),(-q,mult(x,x,ca)))
        z=sum_terms(cb,(1,cube(x)),(q,mult(cube(x),x,cb)))
    return a


def projected(s,k):
    rows=(root/f'proj-{s}-{k}').read_text().splitlines()
    pairs={tuple(line.split()) for line in rows}
    assert len(pairs)==len(rows)
    return pairs


def routes(b):
    groups={}
    for digits in product('12',repeat=8):
        t=''.join(digits)
        key=tuple(sorted(eight(b,t).items()))
        state=(b-sum(map(int,t[::2])))%3
        groups.setdefault(key,[[],[]])[int(bool(state))].append(t)
    ties={tuple(sorted(pair)) for x,y in groups.values() for pair in product(x,y)}
    late=set()
    for digits in product('12',repeat=6):
        t=''.join(digits)
        g=(b-sum(map(int,t[::2])))%3
        if not g: continue
        for q,s in product((1,2),repeat=2):
            if (1-2-q*(g-1)**2+s*(g-2)**2)%3==0:
                late.add((t+'1'+str(q),t+'2'+str(s)))
    assert not late & ties
    return ties,late


by_residue=[routes(b) for b in range(3)]
short=[candidates(b) for b in range(3)]
stems=Counter(beta(s+''.join(t)) for s in ('120','210') for t in product('12',repeat=9))
for b,(ties,late) in enumerate(by_residue):
    print('residue, stems, ties, late',b,stems[b],len(ties),len(late))
print('candidate comparisons',sum(stems[b]*(len(x)+len(y)) for b,(x,y) in enumerate(by_residue)))


def forecast(x,y):
    return x[:14]==y[:14] and (x[14:],y[14:]) in short[beta(x[:14])]


initial=projected(27,80136)
assert initial==projected(1,80136) and len(initial)==4577
missed={p for p in initial if not forecast(*p)}
assert len(missed)==1470
for x,y in initial:
    assert x[:12]==y[:12]
    ties,late=by_residue[beta(x[:12])]
    assert (x[12:],y[12:]) in (late if x[:18]==y[:18] else ties)
exceptional={(w+'12',w+r) for i in '12' for w,r in
             [('21011'+i+'212211221121','22'),('21022'+i+'121122112212','21')]}
assert {p for p in missed if p[0][:18]==p[1][:18]}==exceptional
print('misses by common length',sorted(Counter(next(i for i in range(20) if x[i]!=y[i])
                                                for x,y in missed).items()))
winners={(w+'11211211',w+'11221121') for w in ('210221121122','210222121122')}
for k in (80315,80316):
    assert projected(9,k)==projected(1,k)
    print('still outside forecast',k,sorted(p for p in projected(9,k) if not forecast(*p)))
assert all(forecast(*p) for p in projected(9,80316))
assert projected(27,80567)==winners and not projected(27,80568)

# The projection proof above uses no ledger. Cross-check actual fourth positions.
ledger={}
for line in Path(sys.argv[2]).read_text().splitlines():
    x,y,*t=line.split()
    ledger[x,y]=int(t[3].split(',')[0])
assert initial==set(ledger)
for k in (80136,80315,80316,80567,80568):
    assert projected(1,k)=={p for p,v in ledger.items() if v>k}
print('last fourth by shared length')
for l in [12,13,14,15,18]:
    print(l,max(v for (x,y),v in ledger.items() if x[:l]==y[:l] and x[l]!=y[l]))
