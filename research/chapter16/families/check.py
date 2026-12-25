"""Compare all paired extensions of the nine length-nine exceptional pairs."""
from pathlib import Path
from itertools import product
from collections import Counter
from runpy import run_path
source=Path(__file__).resolve().parents[1]

S=run_path(str(source/'symmetry'/'check.py'))
neg,order,square,rows=(S[k] for k in ('neg','order','square','rows'))

SEEDS=['122111111','122111211','122112211','122211101','122211111','122211212','122221101','122221111','122221212']

def edges(words,cap):
    ans={}
    for w,a,b in rows(len(words[0]),cap,set(words)):
        d,e=order(a),order(b)
        if e!=2*d:
            ans[w]=None
            continue
        s=square(a,cap)
        ans[w]=tuple(order([(x+c*y)%3 for x,y in zip(b,s)]) for c in (-1,1))
    assert len(ans)==len(set(words))
    return ans


def patterns(k,cap):
    suffixes=[''.join(t) for t in product('012',repeat=k)]
    roots=SEEDS+[neg(w) for w in SEEDS]
    measured=edges([w+s for w in roots for s in suffixes],cap)
    return {w:{s:measured[w+s] for s in suffixes if measured[w+s]} for w in roots}


def analyze():
    base={w:e[''] for w,e in patterns(0,500).items()}
    gaps=Counter()
    for w in SEEDS:
        x,y=base[w],base[neg(w)]
        assert min(x)==min(y) and x.index(max(x))!=y.index(max(y))
        gaps[max(y)-max(x)]+=1
        print(w,x,y,max(y)-max(x))
    assert gaps=={-15:2,-4:1,4:4,10:2}
    for k,cap in [(1,800),(2,1800),(3,4000)]:
        desc=patterns(k,cap)
        changes=Counter()
        for w,x in base.items():
            d,m=min(x)//2,max(x)
            a='12'[x.index(min(x))]
            b=neg(a)
            predicted={
                1:{},
                2:{'0'+a:(4*d,m+4*d),'0'+b:(4*d,6*d),
                   a+a:(6*d,min(m+5*d,8*d)),a+b:(6*d,7*d)},
                3:{'001':(4*d,5*d),'002':(4*d,5*d),
                   a+'01':(8*d,9*d),a+'02':(8*d,9*d)}
            }[k]
            assert {s:tuple(sorted(e)) for s,e in desc[w].items()}==predicted
            if w in SEEDS:
                for s,e in desc[w].items():
                    f=desc[neg(w)][neg(s)]
                    assert e.index(min(e))!=f.index(min(f))
                    changes[max(f)-max(e)]+=1
        assert changes=={1:{},2:{0:20,4:6,-4:2,10:4,-15:4},3:{0:36}}[k]
        print('suffix length',k,'gap counts',sorted(changes.items()),flush=True)


def control(tables):
    counts=Counter()
    for n in range(1,8):
        for w,e in tables[n].items():
            d,m=min(e)//2,max(e)
            a='12'[e.index(2*d)]
            b=neg(a)
            for key,s,lo,hi in [('0a','0'+a,4*d,m+4*d),('0b','0'+b,4*d,6*d),
                                ('aa',a+a,6*d,min(m+5*d,8*d)),('ab',a+b,6*d,7*d)]:
                got=tables[n+2][w+s]
                ok=sorted(got)==[lo,hi]
                counts[key,ok]+=1
                if not ok and key=='0a':
                    assert w.endswith(('122','211')) and w[:-2] in tables[n-2]
                    assert 2*max(got)==13*d
    assert [counts[key,False] for key in ('0a','0b','aa','ab')]==[36,0,502,196]
    print('controls',sorted(counts.items()))


if __name__=='__main__':
    import sys
    analyze()
    if '--controls' in sys.argv:
        control({n:S['scan'](n,160 if n<=7 else 400 if n==8 else 800) for n in range(1,10)})
