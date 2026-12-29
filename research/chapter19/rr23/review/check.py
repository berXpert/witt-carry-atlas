"""RR23. Regenerate the longer jets and evaluate on a certified Newton set."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from runpy import run_path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

ROOT = Path(__file__).resolve().parents[2]
OFF = (-2187, -729, -243, -81, -27, *range(0, 37, 3))
POS = [(o, j) for o in (6561, 10935) for j in OFF]
LIMIT = 4


def raw(line):
    word, x, s, _, h, c = line.split()
    data = check_output([sys.argv[1]], input=f'{word} 10971 2\n', text=True)
    a, b = [list(map(int, z)) for z in data.split()]
    assert len(a) == len(b) == 10972
    for z, o in [(a, 6561), (b, 10935)]:
        assert all(not t or i-o in OFF for i, t in enumerate(z[:o+37]))
    q = tuple(z[o+j] for z, o in [(a, 6561), (b, 10935)] for j in OFF)
    assert (q[0], q[18]) == (int(x), int(s))
    return q, int(h), int(c)


def action(k, c):
    out = []
    for i, (o, j) in enumerate(POS):
        # Use the unreduced binomial coefficient on the original exponent.
        binomial = 1
        for r in range(1, (36-j)//k+1):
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
                states[bytes(q)+bytes([h-32805, c*pow(e, h, 3) % 3])] += 1
    for k in range(1, 12):
        nxt = states.copy()
        for c in (1, 2):
            terms = action(k, c)
            for p, n in states.items():
                q = bytearray(p)
                for i, j, a in terms:
                    q[j] = (q[j]+p[i]*a) % 3
                nxt[bytes(q)] += n
        states = nxt
        assert sum(states.values()) == 112*3**k
    return states


def project(states, m):
    # Keys are two lists of m coefficients, then two bytes for target labels.
    parents, masks = Counter(), {}
    for p, n in states.items():
        q = p[:m-1]+p[m:2*m-1]+p[-2:]
        parents[q] += n
        bit = 1 << (3*p[m-1]+p[2*m-1])
        assert not masks.get(q,0) & bit
        masks[q] = masks.get(q,0) | bit
    for p,n in states.items():
        q = p[:m-1]+p[m:2*m-1]+p[-2:]
        assert n*bin(masks[q]).count("1")==parents[q]
    print('uniform sibling multiplicities',len(parents))
    for grid in (True, False):
        shapes = Counter(mask for q, mask in masks.items() if (q[-2]==3)==grid)
        decode = lambda mask: tuple(divmod(i,3) for i in range(9) if mask >> i & 1)
        if not grid:
            grouped = Counter()
            for q,mask in masks.items():
                h = q[-2]+32805
                if h==32808:
                    continue
                branch = 'equal' if q[0]==q[m-1] else 'opposite'
                grouped[h,branch,decode(mask)] += 1
            for (h,branch,shape),n in sorted(grouped.items()):
                print('residual group',h,branch,shape,n)
        if m==18:
            normalized = Counter()
            for q,mask in masks.items():
                if (q[-2]==3)==grid:
                    v12 = q[m-1+9]
                    shape = tuple(sorted(((u+v+v12)%3,v) for u,v in decode(mask)))
                    normalized[shape] += 1
            print('grid' if grid else 'residual', 'normalized lifts', sorted(normalized.items()))
        print('grid' if grid else 'residual', 'lifts',
              sorted((decode(mask), n) for mask,n in shapes.items()))
    for q,n in parents.items():
        assert n%3 == 0
        parents[q] = n//3
    return parents


def ranks(points):
    # RR21's bit-pair arithmetic. Stop after the requested degree.
    ops = run_path(str(ROOT/'rr21/review/check.py'))
    pack, product, insert = (ops[k] for k in ('pack','product','insert'))
    basis = {}
    insert(basis, ((1 << len(points))-1, 0))
    frontier = [v for col in zip(*points) if (v := insert(basis,pack(col)))]
    linear = frontier
    values = [1,len(basis)]
    for _ in range(2,LIMIT+1):
        frontier = [v for u in frontier for w in linear if
                    (v := insert(basis,product(u,w)))]
        values.append(len(basis))
    return values


def evaluate(states, m):
    total = sum(states.values())
    assert total==112*3**(m-7)
    print('trials', total, 'sites', len(states), 'fiber loss', total-len(states))
    print('fiber size and frequency',sorted(Counter(states.values()).items()))
    assert len({p[:-2] for p in states})==len(states)
    print('joint conflicts 0')
    R = sorted(p[:-2] for p in states if p[-2]!=3)
    print('grid',len(states)-len(R),'residual',len(R))
    if len(sys.argv)==3:
        path = Path(sys.argv[2])/f'{3*(m-6)}.txt'
        path.write_text(''.join(''.join(map(str,p))+'\n' for p in R))

    # Recover the grid as an affine embedding of a product. At fixed m,
    # two binary parameters, followed by m-7 ternary parameters.
    def key(p):
        return bytes([p[0]-1,(p[5]-p[m+7])%3-1])+p[m+7:-2]
    n = m-5
    zero = bytes(n)
    axes = [zero[:i]+bytes([1])+zero[i+1:] for i in range(n)]
    low = {key(p):p[:-2] for p in states if p[-2]==3 and sum(key(p))<=LIMIT}
    base = low[zero]
    columns = []
    for j,b in enumerate(base):
        slopes = [(i,(low[a][j]-b)%3) for i,a in enumerate(axes) if low[a][j]!=b]
        columns.append((j,b,slopes))
    # Reconstruct each site, also proving that no two have the same key.
    assert len(states)-len(R)==4*3**(m-7)
    for p in states:
        if p[-2]!=3:
            continue
        a = key(p)
        assert max(a[:2])<=1 and max(a[2:])<=2
        for j,b,slopes in columns:
            v = b
            for i,t in slopes:
                v += t*a[i]
            assert p[j]==v%3
    sample = [low[a] for a in sorted(low, key=lambda a:(sum(a),a),reverse=True)]
    g,r,x = ranks(sample),ranks(R),ranks(R+sample)
    assert g==[sum(sum(a)<=d for a in low) for d in range(LIMIT+1)]
    print('d H_G H_R H_X defect')
    for d,(i,j,k) in enumerate(zip(g,r,x)):
        assert max(i,j)<=k<=i+j
        print(d,i,j,k,i+j-k)


def main():
    states = census()
    for m in (18,17,16):
        print('cut',3*(m-6))
        if m>=17:
            evaluate(states,m)
        states = project(states,m)
    baseline = {}
    for row in (ROOT/'rr8/image/rows.txt').read_text().splitlines():
        q,h,c,n = row.split()
        baseline[bytes(map(int,q))+bytes([int(h)-32805,int(c)])] = int(n)
    assert len(baseline)==26376 and states==baseline
    print('RR8 all labeled multiplicities matched')


if __name__=='__main__':
    main()
