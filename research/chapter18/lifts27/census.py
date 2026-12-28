"""Fixed histories, joint orbits and prefix thresholds at full child precision."""
from core import *


def five(rows):
    for s,m,sparse,single in targets():
        if single:continue
        print(s,sparse)
        points=[]
        for (k,d,z),raw in sorted(rows.items()):
            if (s,m)!=(k,d):continue
            points.append(z)
            for e,y,w,fixed in raw:
                assert fixed
                assert {a for a,p in transport(e,y,m)}=={z}
            print(digits(z[81:]),len(raw),raw[0][2])
        diffs=[{i for i in range(81,108) if x[i]!=y[i]} for x,y in combinations(points,2)]
        assert all(diffs) and {81} in diffs
        for n in range(1,28):
            probes=[tuple(i+324 for i in J) for J in combinations(range(81,108),n)
                    if all(d.intersection(J) for d in diffs)]
            if probes:break
        print('optimal',probes)


def prefixes(rows):
    print('joint',len(rows),'child',len({(s,e) for s,e,y in rows}))
    D=defaultdict(list)
    weighted=Counter()
    for (s,e,y),raw in rows.items():
        b=last(e,y,True)
        weighted[last(e,y,False),b]+=len(raw)
        assert all(bool(eligible(e,y))==bool(eligible(a,c)) for a,c,w,f in raw)
        D[s,e].append((y,b,raw[0][2]))
    previous=(root/'lifts25/expected.txt').read_text().splitlines()[6:37]
    assert weighted==Counter({(s,b):n for s,b,n in (map(int,l.split()) for l in previous)})
    counts=Counter()
    examples={}
    for (s,e),jets in D.items():
        degree=0
        for (a,b,w),(c,d,v) in combinations(jets,2):
            if b==d:continue
            i=next(i+324 for i,(x,y) in enumerate(zip(a,c)) if x!=y)
            degree=max(degree,i)
        kind='pivots' if eligible(e,jets[0][0]) else 'other'
        counts[kind,degree]+=1
        if degree>=420:examples.setdefault((kind,degree),(s,jets))
    for k,n in sorted(counts.items()):print(*k,n)
    for k,(s,jets) in sorted(examples.items()):
        print('example',*k,s)
        for y,b,w in jets:print(w,b,digits(y[81:]))


def run(rows):
    five(rows)
    prefixes(rows)


if __name__=='__main__':
    run(collect(generate()))
