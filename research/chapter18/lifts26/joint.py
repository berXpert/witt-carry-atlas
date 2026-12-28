"""Allow every joint transport to the two full E representatives."""
from collections import Counter,defaultdict
from stabilizer import orb
from witness import transport


def check(words,amb):
    targets={(s,list(orb['reduce_pair'](e,j[0][1]))[-1][1]) for s,e,j in amb}
    assert len(targets)==2
    narrow=defaultdict(set)
    full=defaultdict(set)
    rows=Counter()
    for (sig,e,y),word in words.items():
        for s,m in targets:
            if sig!=s:continue
            lifts=list(transport(e,y,m))
            if not lifts:continue
            from stabilizer import last
            b=last(e,y,True)
            rows[s,b]+=1
            for a,path in lifts:
                narrow[s,m,a[:102]].add(b)
                full[s,m,a[:103]].add(b)
    assert all(len(vals)==1 for vals in full.values())
    assert any(len(vals)>1 for vals in narrow.values())
    for k,v in sorted(rows.items()):print('incoming',*k,v)
    for j,tab in ((425,narrow),(426,full)):
        for k,v in sorted(Counter(tuple(sorted(vals)) for vals in tab.values()).items()):
            print('normalized',j,k,v)
