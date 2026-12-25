from summarize import *
folder=sys.argv[1]
for n in range(1,13):
 t=dict(load(folder,n))
 if n in (8,9):
    edges={r[2:] for r in t.values() if r[2]!=r[3]}
    assert edges=={tuple(map(int,l.split())) for l in open(Path(__file__).resolve().parents[1]/'offset'/f'edges{n}.txt')}
 if n>=2:
    assert all(r[2:]==(t[w+'1'][0],t[w+'2'][0]) for w,r in prev.items())
 prev=t if n<12 else None
 if n<7:continue
 bad=[w for w in t if w<neg(w) and t[w][2]!=t[w][3] and t[w][2:]!=t[neg(w)][2:][::-1]]
 tie_count=sum(1 for w in t if w.startswith('122') and t[w][2]!=t[w][3])
 print(n,'122 ties',tie_count,'exceptions',len(bad))
 assert all(w.startswith('122') for w in bad)
 for w in bad:
    candidates=[''.join(p)+w[3:] for p in product('012',repeat=3)]
    hits=[v for v in candidates if t[v][2]!=t[v][3] and t[v][2:]!=t[neg(v)][2:][::-1]]
    assert w in hits and all(x[:3] in ('122','211') for x in hits)
    if len(hits)>1: print('both orientations',w,hits[1])
 if bad:
    print('depth mismatch',sum(t[w][0]!=t[neg(w)][0] for w in bad))
