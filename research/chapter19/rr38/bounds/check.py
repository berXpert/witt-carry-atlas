"""RR38. Normalize to five presentations using only early grid linears."""
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
root = Path(__file__).resolve().parents[2]
log = StringIO()
with redirect_stdout(log):
    rr37 = run_path(str(root/'rr37/check.py'))
assert log.getvalue()==(root/'rr37/expected.txt').read_text()
tables,span,add,insert,transport,inverse = (
    rr37[k] for k in ('tables','span','add','insert','transport','inverse'))

# Verify X-E=s-x on the entire nonspecial residual at this cutoff.
sites = [tuple(map(int,s)) for s in (Path(sys.argv[1])/'45.txt').read_text().splitlines()]
assert len(set(sites))==708
assert sum(bool(p[2]) for p in sites)==384
for p in sites:
    if p[2]:
        assert p[4]==p[0] and p[25]==p[21]
        assert (2*p[4]+p[25]-p[21]+p[0])%3==0


def normalize(sig,J,K,B,i):
    # Indices after Z. Add a(s-x) + b(-X-S) to raw jet j.
    r = [{k:1} for k in range(49)]
    def shift(j,a,b=0):
        for k,v in ((1,-a),(22,a),(5,-b),(26,-b)):
            add(r[j+1],k,v)
    d = sig-1
    for j in (0,2,4,24):
        shift(j,d)
    for j in (21,22,25):
        shift(j,-d)
    for j,c in ((8,d),(11,J),(17,K)):
        shift(j,-c)
        shift(j+21,c)
    shift(14,-B,i)
    shift(35,B-d,i)
    for a,b,c in ((43,45,46),(44,47,48)):
        r[a] = {a:sig}
        add(r[a],c,d)
        add(r[b],c,-d)
    return r


def admissible(r):
    assert r[0]=={0:1}
    for j in range(1,43):
        delta = r[j].copy()
        add(delta,j,-1)
        # Only s-x and E can occur. Both vanish on the entire grid.
        assert delta.keys()<={1,22,5,26}
        assert (delta.get(1,0)+delta.get(22,0))%3==0
        assert delta.get(5,0)==delta.get(26,0)
        assert all((k-1)%21<=(j-1)%21 for k in delta)
    assert all(min(row)>=43 for row in r[43:])


seen = set()
for size,sign,rep in ((64,0,22),(66,1,19),(66,2,25),(70,1,1),(70,2,4)):
    bases = span(tables[rep])[0]
    checks = 0
    ids = Counter()
    for row in rr37['old']['data']:
        sig,J,K,A,B,C,i,n = (int(row[k]) for k in ('sign','J','K','A','B','C','small','table'))
        if int(row['size'])!=size or sig*(A+C)%3!=sign:
            continue
        r = normalize(sig,J,K,B,i)
        back = inverse(r)
        admissible(r)
        admissible(back)
        for d,terms in tables[n]:
            assert not insert(bases[d],transport(terms,back)), (size,n,d,terms)
            checks += 1
        ids[n] += 1
    assert rep in ids and seen.isdisjoint(ids) and sum(ids.values())==(324 if size==64 else 162)
    seen.update(ids)
    print(size,'sign',sign,'rep',rep,'minima',sum(ids.values()),'tables',len(ids),'relations',checks)
assert seen==set(tables)
