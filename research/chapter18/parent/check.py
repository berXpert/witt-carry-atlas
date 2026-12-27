"""Factor the two existing censuses by the parent unit-step action."""
from collections import defaultdict
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parents[1]


def records(path, header):
    lines = (ROOT / path).read_text().splitlines()
    for line in lines[lines.index(header) + 1:]:
        yield tuple(map(int, line.split()))


def trits(values):
    return ''.join(map(str, values))


def project(u, v, w, z, r, p):
    R, Q = (r-u*v) % 3, (p-u*w) % 3
    return u, R, Q, (w+v*R) % 3, (z+v*Q) % 3


def check():
    graph, parents, _ = run_path(str(ROOT / 'spectra/audit.py'))['load']()
    small = {i for i, row in enumerate(graph) if row[:2] == (54,108)}
    sources = {j for i in small for j in parents[i]}
    assert len(small) == 11 and len(sources) == 15
    for j in sources:
        d,e,zero,pos,neg = graph[j]
        assert (d,e) == (36,54) and zero not in small and {pos,neg} <= small
        assert all(graph[i][2] != j for i in parents[j])
    print('small targets',len(small),'unit-ending parent vertices',len(sources))
    data = {}
    for s,u,v,w,z,r,p,q,V,b,j,c,*ks in records(
            'scaling/joint.txt', 's g54 g72 g78 g80 E126 E132 E134 valuation last J/k c scales'):
        for k in ks:
            data[k,s,u,v,w,z,r,p,V] = (q,b,j,c)
    assert len(data) == 209
    extras = {key: (0,0) for key in data if key[0] == 1}
    pair = run_path(str(ROOT / 'arcs/check.py'))['ghost_reader'](411)
    for s,u,v,w,z,a,r,p,q,f,V,b,word in records(
            'decoder/expected.txt',
            's g162 g216 g234 g240 g242 E378 E396 E402 E404 order digit example'):
        key = 3,s,u,v,w,z,r,p,V
        assert data[key][:2] == (q,b) and key not in extras
        extras[key] = a,f
        # Independent parent coefficients for one word per larger-scale key.
        A,B = pair(str(word)[:-1])
        assert not any(A[:108]) and A[108] == s
        assert not any(A[109:126]) and not any(B[:162])
        assert (s*B[162]-u) % 3 == 0
        assert (s*B[216]-v-s*b) % 3 == 0
        for i, g, e in [(126,w,r),(132,z,p),(134,a,q)]:
            # E[i*3] = s*A[i] + u*g[i*3-162]
            earlier = {126:v,132:w,134:z}[i]
            assert (s*A[i] + u*earlier - e) % 3 == 0
            assert (s*B[108+i] + b*A[i] - g) % 3 == 0
    assert extras.keys() == data.keys()

    omitted = {}
    # For each projected parent, store candidate M and the V seen at each v.
    options = defaultdict(lambda: defaultdict(lambda: defaultdict(set)))
    for key, (q,b,j,c) in data.items():
        k,s,u,v,w,z,r,p,V = key
        K = project(u,v,w,z,r,p)
        a,f = extras[key]
        h = (q-u*z) % 3
        L = (a+v*h) % 3
        assert omitted.setdefault(K,(h,L)) == (h,L)
        M = (v+s*b) % 3
        options[K][M][v].add(V)
    assert len(options) == 39
    print('K h L M [shared v and V sets in M order]')
    for K, candidates in sorted(options.items()):
        for M, obs in candidates.items():
            assert set(obs) == {0,1,2} - {M}
        ms = sorted(candidates)
        fields = [trits(K), *omitted[K], trits(ms)]
        if len(ms) > 1:
            i,j = ms
            v = (-i-j) % 3
            assert candidates[i][v].isdisjoint(candidates[j][v])
            fields.extend([v, *[','.join(map(str, sorted(candidates[m][v]))) for m in ms]])
        print(*fields)

    used = set()
    for key, (q,b,j,c) in data.items():
        k,s,u,v,w,z,r,p,V = key
        K = project(u,v,w,z,r,p)
        h,L = omitted[K]
        a = (L-v*h) % 3
        f = u*a % 3
        assert (a,f) == extras[key] and q == (h+u*z) % 3
        ms = set(options[K]) - {v}
        if len(ms) > 1:
            used.add(key[1:])
            assert r == p == q == a == f == 0
            ms = {m for m in ms if V in options[K][m][v]}
        M, = ms
        assert s*(M-v) % 3 == b
        order, term = next((n,x) for n,x in zip(
            (216,234,240,242), (u+r,v+p+u*r,w+q+u*p,z+f+u*q)) if x % 3)
        assert j == order and (c+u*term) % 3 == 0
    print('profiles with scale',len(data),'without',len({key[1:] for key in data}))
    print('need order',len(used))
    print('parent ghost checks',sum(key[0] == 3 for key in data))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check()
