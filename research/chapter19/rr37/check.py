"""RR37. Pointwise grid substitutions and graded presentation transport."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parents[1]
log = StringIO()
with redirect_stdout(log):
    old = run_path(str(root/'rr35/check.py'))
assert log.getvalue()==(root/'rr35/expected.txt').read_text()
tables,span,add,insert,transport = (old[k] for k in ('tables','span','add','insert','transport'))


def slope():
    r = [{k:1} for k in range(49)]
    # Shift repeated x,s by E, v by E, t by -X-E.
    for j in (0,2,4,21,24,25,22,14,35):
        c = 1 if j in (22,35) else -1
        for k in (5,26):
            add(r[j+1],k,c)
    add(r[21],26,1)
    add(r[42],26,-1)
    for k in (43,44):
        add(r[k],46 if k==43 else 48,-1)
    add(r[45],46,1)
    r[46] = {46:2}
    r[47] = {47:2,48:2}
    return r


def normalize(sig,J,K,B,i):
    r = [{k:1} for k in range(49)]
    # Add a*(X-E)+b*E to a raw jet. X=U[-27], E=-X-V[-27].
    def shift(j,a,b=0):
        add(r[j+1],5,2*a-b)
        add(r[j+1],26,a-b)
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


def compose(first,second):
    rows = []
    for row in first:
        out = {}
        for j,a in row.items():
            for k,b in second[j].items():
                add(out,k,a*b)
        rows.append(out)
    return rows


def inverse(r):
    m = [dict(row) for row in r]
    for j,row in enumerate(m):
        row[49+j] = 1
    for j in range(49):
        p = next(k for k in range(j,49) if m[k].get(j))
        m[p],m[j] = m[j],m[p]
        m[j] = {k:v*m[j][j]%3 for k,v in m[j].items()}
        for k,row in enumerate(m):
            if k!=j and j in row:
                a = row[j]
                for q,b in m[j].items():
                    add(row,q,-a*b)
    result = [{k-49:b for k,b in row.items() if k>=49} for row in m]
    old['inverse_check'](r,result)
    old['inverse_check'](result,r)
    return result


def pointwise(r):
    # Both permitted corrections vanish on the entire grid.
    assert r[0]=={0:1}
    for j in range(1,43):
        delta = r[j].copy()
        add(delta,j,-1)
        assert delta.keys()<={5,26}
    assert all(min(row)>=43 for row in r[43:])


seen = set()
for size,rep in ((64,22),(66,19),(70,1)):
    bases = span(tables[rep])[0]
    cases = checks = flips = 0
    ids = set()
    for row in old['data']:
        if int(row['size'])!=size:
            continue
        sig,J,K,A,B,C,i,n = (int(row[k]) for k in ('sign','J','K','A','B','C','small','table'))
        r = normalize(sig,J,K,B,i)
        if sig*(A+C)%3==2:
            r = compose(slope(),r)
            flips += 1
        back = inverse(r)
        pointwise(r)
        pointwise(back)
        for d,terms in tables[n]:
            assert not insert(bases[d],transport(terms,back)), (size,n,d,terms)
            checks += 1
        cases += 1
        ids.add(n)
    assert cases==324 and seen.isdisjoint(ids)
    seen.update(ids)
    print(size,'rep',rep,'minima',cases,'tables',len(ids),'flips',flips,'relations',checks)
assert seen==set(tables)
