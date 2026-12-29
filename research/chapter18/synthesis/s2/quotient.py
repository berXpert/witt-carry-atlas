"""A finite separating family on actual K6 rows. Use no ratio in a signature."""
from collections import defaultdict, Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError('enable assertions')
root = Path(__file__).resolve().parents[2] / 'contact-class'
sys.path[:0] = [str(root / ('k'+str(i))) for i in (13,12,11,10,9,8,7,5)]
import contact27


def columns(w):
    # Full sparse column in ascending T powers, without dividing out the gcd.
    x, s = 3-int(w[0]), int(w[0])
    a, b = [x], [x]
    for p, q in zip(map(int, w[1::2]), map(int, w[2::2])):
        s = (s-p)%3
        c, e = x*p, q*s
        u = [0]+a
        v = [0]+[(c*i+j)%3 for i,j in zip(a,b)]
        for k,(i,j) in enumerate(zip(a,b)):
            u[k] = (u[k]+c*(1+e)*i+e*j)%3
        a,b = u,v
    return x,s,a,b


@lru_cache(None)
def sparse(w):
    x,s,a,b = columns(w)
    if s==0:
        return 'nontie'
    row = [0]*(len(a)+1)
    for i,(u,v) in enumerate(zip(a,b)):
        row[i] += s*v-x*u
        row[i+1] += s*u+x*v
    for i in reversed(range(len(row))):
        if row[i]%3:
            return (-3**i, row[i]%3)
    return None


def origins(path):
    # Only use K13's encoder to attach names to realizable cuts.
    words = [''.join(p) for p in product('12', repeat=9)]
    found, cuts = {}, set()
    with open(path,'rb') as f:
        for z in range(320):
            for w in words:
                row = f.read(648)
                assert len(row)==648
                a,b = row[:93],row[324:417]
                if (w,a,b) in cuts:
                    continue
                cuts.add((w,a,b))
                key = contact27.save(bytes(162)+a, bytes(324)+b)
                found.setdefault(key,w)
        assert not f.read(1)
    assert len(cuts)==1240 and len(found)==291
    return found


def dictionaries(keys):
    # Flatten the saved *positive and zero* offsets without calling decode.
    base = json.loads((root/'k5/lookup.json').read_text())
    choices = defaultdict(set)
    for name,i in base['readings'].items():
        choices[name[:6]].add(i)
    layers = [json.loads((root/f'k{k}/table.json').read_text())
              ['smallStates' if k==10 else 'states'] for k in (13,12,10,8,7)]
    out = {}
    for key in keys:
        h, u = {}, key
        for layer in layers:
            u, entry = layer[u]
            h.update(entry)
        idx = sorted(choices[u[:6]])[int(u[6:],3)]
        h.update(base['outputs'][idx][1])
        out[key] = {t:tuple(v) for t,v in h.items()}
        assert all(r>=0 and c in (1,2) for r,c in out[key].values())
    return out


def main(path):
    origin = origins(path)
    hits = dictionaries(origin)
    # Check the optional 11-unit extension on every unit word and every label.
    dist = Counter(sparse(''.join(p)) for p in product('12', repeat=11))
    assert None not in dist and dist['nontie']==704
    print('11-unit nonties and ties',dist['nontie'],sum(dist.values())-dist['nontie'])
    sig = {k:[] for k in origin}
    for n in range(1,10):
        if n<=4:
            tests = sorted(''.join(t) for t in product('12', repeat=2*n))
        else:
            # Select one explicit suffix per pair of still equal signatures
            # whenever the silent answers at this horizon can split them.
            buckets = defaultdict(list)
            for k in origin:
                buckets[tuple(sig[k])].append(k)
            chosen = set()
            for group in buckets.values():
                for i,j in combinations(group,2):
                    left = {t:v for t,v in hits[i].items() if len(t)==2*n}
                    right = {t:v for t,v in hits[j].items() if len(t)==2*n}
                    assert left.keys()==right.keys()
                    diff = [t for t in left if left[t]!=right[t]]
                    if diff:
                        chosen.add(min(diff))
            tests = sorted(chosen)
        for t in tests:
            for key,w in origin.items():
                v = sparse(w+t)
                assert (v is None)==(t in hits[key])
                if v is None:
                    v = hits[key][t]
                if n>1:
                    sig[key].append(v)
                if v=='nontie':
                    expected = v
                else:
                    r,c = v
                    u = Fraction(r,81*3**n)
                    expected = (u,c,(9+u)/378)
                assert contact27.decode_all(key,t)==expected
        if n>1:
            print('units, new tests, signatures', 9+2*n, len(tests),
                  len(set(map(tuple,sig.values()))))
        if n==4:
            assert len({(k[:6],tuple(v)) for k,v in sig.items()}) == len(set(map(tuple,sig.values())))
    assert len(set(map(tuple,sig.values())))==291


if __name__ == '__main__':
    main(sys.argv[1])
