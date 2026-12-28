"""Keep every word witness, including repetitions discarded by lifts25."""
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import sys
from joint import label
sys.path.insert(0,str(Path('../lifts28').resolve()))
from classify import images, targets, digits
from words import collect, extend, pairs, mul


def histories():
    words=defaultdict(list)
    for A,B,w in collect():
        words[A,B].append(w)
    assert len(words)==4622 and sum(map(len,words.values()))==104*128
    for (A,B),prefixes in words.items():
        for a,b in pairs:
            U,V,_=extend(A,B,27,a,b)
            for c,d in pairs:
                X,W,Y=extend(U,V,81,c,d)
                s=Y[0]
                if not s:continue
                sig=''.join(str(s*X[i]%3) for i in (0,162,216,234,240,242))
                if sig!='110000':continue
                E=bytes((s*x-y)%3 for x,y in zip(W,mul(X,X,324)))
                assert not any(E[:162])
                yield s,E[162:],Y[:108],prefixes,f'{a}{b}{c}{d}'


def check():
    table=Path('../lifts28/expected.txt').read_text().splitlines()
    target={}
    for sig,m,sparse,single in targets():
        if sig[1:]!='110000':continue
        s=int(sig[0])
        j=table.index(sig+' single '+sparse)
        target[s]=m,[set(t.split()[2:]) for t in table[j+1:j+3]]
    seen=defaultdict(set)
    groups=defaultdict(set)
    transport=lru_cache(None)(images)
    for s,e,y,prefixes,tail in histories():
        m,orbits=target[s]
        points=transport(e,y,m)
        if not points:continue
        assert all({i+324:a for i,a in enumerate(t[:81]) if a}=={324:s,402:3-s} for t in points)
        v=orbits.index({digits(t[81:]) for t in points})
        assert label(s,e,y)==v
        seen[s,v].add((e,y))
        for prefix in prefixes:
            groups[s,v,prefix[-7:]+tail].add(len(prefix)-7)
    expected={}
    for s,suffix in ((1,'21221111122'),(2,'12112222211')):
        expected[s,0,suffix]=set(range(1,104))
        expected[s,1,suffix]={0}
    assert dict(groups)==expected
    assert {k:len(S) for k,S in seen.items()}=={(s,v):9-8*v for s in (1,2) for v in (0,1)}
    for k,S in sorted(groups.items()):
        print(k,len(S),min(S),max(S))
    print(sorted((k,len(S)) for k,S in seen.items()))


if __name__=='__main__':
    check()
