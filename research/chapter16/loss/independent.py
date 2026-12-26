"""Second cover check via all distinct unions up to size three."""
from census import D,build,TemporaryDirectory,Path,subprocess,groupby,combinations,sys
with TemporaryDirectory() as tmp:
    build(D/'ancestry/scan.cpp',Path(tmp))
    rows=subprocess.check_output([tmp+'/rows','11']).splitlines()
with open(Path(sys.argv[1])/'atlas11') as f:
    orders=[tuple(map(int,l.split()))[2:] for l in f]
assert len(orders)==len(rows)==3**11
key=lambda i:rows[i][:756]
pairs=[p for _,g in groupby(sorted(range(len(rows)),key=key),key) for p in combinations(g,2)]
assert len(pairs)==539
for target,answer in [(orders,(873,975,1003)),(range(len(rows)),(810,843,951,956))]:
    req=[(i,j) for i,j in pairs if target[i]!=target[j]]
    cols={d:sum(1<<k for k,(i,j) in enumerate(req) if rows[i][d-2]!=rows[j][d-2]) for d in range(758,1024)}
    full=(1<<len(req))-1
    assert all(any(cols[d]>>k&1 for d in answer) for k in range(len(req)))
    assert all(a|b!=full for a,b in combinations(cols.values(),2))
    if len(answer)==4:
        assert all(a|b|c!=full for a,b,c in combinations(cols.values(),3))
    print(len(req),answer,'verified')
