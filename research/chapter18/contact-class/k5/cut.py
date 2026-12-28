"""Compare residual functions on the nine-unit cut."""
from data import sys,Path,json,slots,ratio,machine,alphabet,Counter
from collections import defaultdict,deque
from itertools import combinations
from functools import lru_cache


@lru_cache(None)
def separate(i,j,promise):
    if i==j:
        return None
    todo = deque([(i,j,'')])
    seen = set()
    while todo:
        p,q,t = todo.popleft()
        if p==q or (p,q) in seen:
            continue
        seen.add((p,q))
        (a,A),(b,B) = (machine['states'][k] for k in (p,q))
        if a!=b and (not promise or (a and b)):
            return t,a,b
        todo.extend((u,v,t+d) for u,v,d in zip(A,B,alphabet))
    return None


def measure(rows):
    groups = defaultdict(list)
    for w,r in rows.items():
        r['a'],r['b']=bytes.fromhex(r['a']),bytes.fromhex(r['b'])
        r['early']=tuple(sorted((t,tuple(o)) for t,o in r['early'].items()))
        groups[ratio(*slots(w.lstrip('0')),8)].append(w)
    print('inputs',len(rows),'ratio keys',len(groups),'late states',len({r['q'] for r in rows.values()}))
    for mode in ('late','early','both'):
        bad = []
        hist = Counter()
        same_late = []
        for g in groups.values():
            def key(w):
                r = rows[w]
                return (r['q'] if mode!='early' else None,r['early'] if mode!='late' else None)
            hist[len(set(map(key,g)))]+=1
            for u,v in combinations(g,2):
                a,b = rows[u],rows[v]
                assert [t for t,_ in a['early']]==[t for t,_ in b['early']]
                if key(u)==key(v):
                    continue
                if a['q']!=b['q']:
                    assert separate(a['q'],b['q'],True)
                else:
                    same_late.append((u,v))
                bad.append((u,v))
        print(mode,'classes per ratio',sorted(hist.items()),'conflicts',len(bad),'same K2',len(same_late),same_late[:1])
        def first(u,v):
            for i in range(-81,460):
                if any(rows[u][k][base+i]!=rows[v][k][base+i] for k,base in [('a',243),('b',405)]):
                    return i
            return 460
        if bad:
            i,u,v=max((first(u,v),u,v) for u,v in bad)
            a,b=rows[u],rows[v]
            print('last',i,u,v,'late',separate(a['q'],b['q'],True),
                  'early',next(((p,q) for p,q in zip(a['early'],b['early']) if p!=q),None))
        if mode=='both':
            return bad,groups


if __name__=='__main__':
    measure(json.loads(Path(sys.argv[1]).read_text()))
