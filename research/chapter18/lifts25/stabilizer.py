"""Last widths reachable while moving Y405 by an E stabilizer."""
from words import root
from runpy import run_path
from collections import Counter,defaultdict

orb=run_path(str(root/'lifts24/orbit.py'))
envelope,first,neg,step=map(orb.get,('envelope','first','neg','step'))


def starts(e,y):
    for a,b,s in ((e,y,1),(neg(e),neg(y),2)):
        for c in range(3):
            yield step(a,1134,1,c),step(b,324,1,c),bytes([s,c])


def cut(a,b,d,skip):
    return next((d*(i-81) for i in range(skip,len(a)) if a[i]!=b[i]),81)


def last(e,y,pure):
    de=envelope(e,1134)
    dy=envelope(y,324)
    def search(a,b,h):
        stop=cut(a,e,1,81)
        pivot=first(de,h,162)-81
        if pure:
            stop=min(stop,cut(b,y,3,82))
            pivot=min(pivot,3*(first(dy,h,108)-81))
        if stop<pivot or stop==81:return stop
        # If a later step could improve this branch, vary the next coefficient.
        best=0
        for c in range(3):
            z=search(step(a,1134,h,c),step(b,324,h,c) if pure else b,h+1)
            if z==81:return z
            best=max(best,z)
        return best
    best=0
    for a,b,_ in starts(e,y):
        if y[81]==b[81]:continue
        best=max(best,search(a,b,2))
        if best==81:break
    return best


def classify(words):
    count=Counter()
    keys=defaultdict(dict)
    for k,word in words.items():
        sig,e,y=k
        s=last(e,y,False)
        b=last(e,y,True) if s else 0
        assert b<=s
        count[s,b]+=1
        keys[sig,e,y[81],s].setdefault(b,word)
    print(sum(count.values()),len(count),sum(n for (s,b),n in count.items() if s>b),
          sum(n for (s,b),n in count.items() if s==81 and s>b))
    examples=[(k,d) for k,d in keys.items() if len(d)>1]
    print('different thresholds',len(examples))
    for (sig,e,z,s),d in examples[:4]:
        print(sig,z,s,d)
    for (s,b),n in sorted(count.items()):print(s,b,n)
