"""RR22. Regenerate the longer jets and evaluate on a certified Newton set."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from runpy import run_path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

ROOT = Path(__file__).resolve().parents[2]
OFF = (-2187, -729, -243, -81, -27, *range(0, 31, 3))
POS = [(o, j) for o in (6561, 10935) for j in OFF]
LIMIT = 6


def raw(line):
    word, x, s, _, h, c = line.split()
    data = check_output([sys.argv[1]], input=f'{word} 10965 2\n', text=True)
    a, b = [list(map(int, z)) for z in data.split()]
    assert len(a) == len(b) == 10966
    for z, o in [(a, 6561), (b, 10935)]:
        assert all(not t or i-o in OFF for i, t in enumerate(z[:o+31]))
    q = tuple(z[o+j] for z, o in [(a, 6561), (b, 10935)] for j in OFF)
    assert (q[0], q[16]) == (int(x), int(s))
    return q, int(h), int(c)


def action(k, c):
    out = []
    for i, (o, j) in enumerate(POS):
        # Use the unreduced binomial coefficient on the original exponent.
        binomial = 1
        for r in range(1, (30-j)//k+1):
            binomial = binomial*(o+j+1-r)//r
            a = binomial * pow(c, r, 3) % 3
            if a:
                out.append((i, POS.index((o, j+r*k)), a))
    return out


def census():
    lines = [l for l in (ROOT/'rr5/ghost/rows.txt').read_text().splitlines()
             if int(l.split()[4]) >= 32805]
    assert len(lines) == 56
    states = Counter()
    with ThreadPoolExecutor(6) as pool:
        for p, h, c in pool.map(raw, lines):
            for e in (1, 2):
                q = tuple(v*pow(e, o+j, 3) % 3 for v, (o, j) in zip(p, POS))
                states[q, h, c*pow(e, h, 3) % 3] += 1
    for k in range(1, 10):
        nxt = states.copy()
        for c in (1, 2):
            terms = action(k, c)
            for (p, h, trit), n in states.items():
                q = list(p)
                for i, j, a in terms:
                    q[j] = (q[j]+p[i]*a) % 3
                nxt[tuple(q), h, trit] += n
        states = nxt
        assert sum(states.values()) == 112*3**k
    return states


def audit(states):
    counts, projection = Counter(), Counter()
    pieces, targets, lifts = defaultdict(set), defaultdict(set), defaultdict(set)
    for (p, h, c), n in states.items():
        counts[p] += n
        targets[p].add((h, c))
        pieces[h == 32808].add(p)
        key = p[:15]+p[16:31]
        projection[key, h, c] += n
        lifts[key].add((p[15], p[31]))
    total = sum(counts.values())
    print('trials', total, 'sites', len(counts), 'fiber loss', total-len(counts))
    print('fiber size and frequency', sorted(Counter(counts.values()).items()))
    print('joint conflicts', sum(len(v)>1 for v in targets.values()))
    rr8 = (ROOT/'rr8/image/rows.txt').read_text().splitlines()
    baseline = {(tuple(map(int, q)), int(h), int(c)):3*int(n)
                for q, h, c, n in map(str.split, rr8)}
    assert len(baseline) == len(rr8) == 26376
    assert projection == baseline
    print('RR8 multiplicities x3 matched, lift histogram',
          sorted(Counter(map(len, lifts.values())).items()))
    G, R = pieces[True], pieces[False]
    assert G.isdisjoint(R) and len(G)+len(R) == len(counts)
    print('grid', len(G), 'residual', len(R))
    for name, sites in [('grid', G), ('residual', R)]:
        parents = {p[:15]+p[16:31] for p in sites}
        shapes = Counter(tuple(sorted(lifts[k])) for k in parents)
        splits = Counter(tuple(sorted(counts[k[:15]+(u,)+k[15:]+(v,)]
                                      for u,v in lifts[k])) for k in parents)
        print(name, 'RR8 parents', len(parents), 'shapes', sorted(shapes.items()))
        print(name, 'child multiplicities', sorted(splits.items()))
    return G, R


def newton(G):
    # Normalize x and delta to {0,1}, then take V6 through V30.
    params = {(p[0]-1, (p[5]-p[23])%3-1, *p[23:]):p for p in G}
    assert len(params) == len(G) == 4*3**9
    zero = (0,)*11
    base = params[zero]
    axes = [params[zero[:i]+(1,)+zero[i+1:]] for i in range(11)]
    slopes = [[(y-x)%3 for y in col] for x, col in zip(base, zip(*axes))]
    columns = [(i, [(j, v) for j,v in enumerate(row) if v])
               for i,row in enumerate(slopes)]
    nodes = []
    for a, p in params.items():
        assert min(a[:2]) >= 0 and max(a[:2]) <= 1
        for i, slope in columns:
            assert p[i] == (base[i]+sum(t*a[j] for j,t in slope))%3
        if sum(a) <= LIMIT:
            nodes.append((sum(a), a, p))
    nodes.sort(reverse=True)
    return [p for _,_,p in nodes], [sum(h<=d for h,_,_ in nodes) for d in range(LIMIT+1)]


def main():
    G, R = audit(census())
    sample, grid = newton(G)
    ranks = run_path(str(ROOT/'rr21/review/check.py'))['ranks']
    r = sorted(R)
    g, a, b = ranks(sample), ranks(r), ranks(r+sample)
    assert g == grid and len(b) == LIMIT+1
    print('d H_G H_R H_X defect')
    for d,(i,j,k) in enumerate(zip(g,a,b)):
        assert max(i,j) <= k <= i+j
        print(d, i, j, k, i+j-k)


if __name__ == '__main__':
    main()
