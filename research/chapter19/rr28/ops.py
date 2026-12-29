"""RR26 supported-space operations with variable jet length."""
from pathlib import Path
from runpy import run_path

base = run_path(str(Path(__file__).resolve().parents[1]/'rr26/review/check.py'))
for name in ('insert','pack','multiply','orthogonal','dot','supports','weight',
             'defect','select','complete','passes','plus'):
    globals()[name] = base[name]


def load(path,size):
    pts = [tuple(map(int,s)) for s in Path(path).read_text().splitlines()]
    assert len(pts)==len(set(pts))==size
    assert all(len(p)==len(pts[0]) and len(p) in (34,36,40,42) and max(p)<3 for p in pts)
    return sorted(pts)


def small_chart(p):
    m = len(p)//2
    if not p[2]:
        return 'T'
    if not p[m+5]:
        return 'M'
    return 'E' if p[0]==p[m] else 'O'


def restrictions(p):
    # Discard grid generators involving coordinates beyond the cutoff.
    m = len(p)//2
    pad = (0,)*(23-m)
    forms = base['restrictions'](p[:m]+pad+p[m:]+pad)
    return forms[:11+m-6]+forms[-1:]


def filtration(pts,limit=10):
    # Earlier sites occupy low bits. K starts with linear grid equations,
    # plus one quadratic at degree two. Products grow one degree at a time.
    linear,C,K = {},{},{}
    for col in zip(*reversed(pts)):
        insert(linear,pack(col))
    *forms,quad = map(pack,zip(*map(restrictions,reversed(pts))))
    levels = [[insert(C,((1<<len(pts))-1,0))],[]]
    yield C.copy(),K.copy()
    for d in range(1,limit+1):
        for j,basis in enumerate((C,K)):
            additions = [t for u in levels[j] for v in linear.values()
                         if (t:=insert(basis,multiply(v,u)))]
            if j and d<=2:
                for row in forms if d==1 else [quad]:
                    if (t:=insert(K,row)):
                        additions.append(t)
            levels[j] = additions
        assert all(not insert(C,k) for k in K.values())
        yield C.copy(),K.copy()
