"""Independent small-word tests by substitution into complete Chapter 15 polynomials."""
from functools import lru_cache
from itertools import product
from pathlib import Path
from runpy import run_path
from pair import transition

root = Path(__file__).resolve().parents[2]
response = run_path(str(root/'chapter15/review/check.py'))['response']
interpolate = run_path(str(root/'chapter16/suffix27/central.py'))['interpolate']


@lru_cache(None)
def rev(word):
    return [0]+response(word)[::-1]


def multiply(f, g):
    # Every slot is at most 4 times the number of input terms.
    b = (4*min(len(f), len(g))).bit_length()
    step = (b+7)//8
    a = int.from_bytes(b''.join(x.to_bytes(step, 'little') for x in f), 'little')
    b = int.from_bytes(b''.join(x.to_bytes(step, 'little') for x in g), 'little')
    out = (a*b).to_bytes((len(f)+len(g)-1)*step, 'little')
    return [int.from_bytes(out[k:k+step], 'little')%3 for k in range(0, len(out), step)]


def words(k):
    return map(''.join, product('012', repeat=k))


def pair_test(n, masks):
    N = 3**(n-2)
    h = 9*N+2
    for w in words(n-3):
        actual = interpolate((rev(w+xy+'0')[h] for xy in words(2)), 2)
        state = [rev(w+'0'*b) for b in range(3)]

        @lru_cache(None)
        def monomial(i, j, k):
            if i+j+k == 0:
                return [1]
            exponents = [i, j, k]
            b = next(t for t, x in enumerate(exponents) if x)
            exponents[b] -= 1
            return multiply(state[b], monomial(*exponents))[:h+1]

        for (a, b), terms in masks.items():
            expected = sum(v*monomial(i, j, k)[h-N*d] for (d, i, j, k), v in terms.items())
            assert expected%3 == actual[3*a+b]
        monomial.cache_clear()
    print('terminal pair', n, 3**(n-3), 'states', 8*3**(n-3), 'entries')


def trit_test(n):
    j = (n-1)//2
    q = n-1-j
    h = 3**n+2
    slots = []
    for k, e in enumerate(product(range(3), repeat=q)):
        if k == 0:
            continue
        r = j+1+next(t for t, x in enumerate(e) if x)
        loss = 1+sum(x*(3**b-1) for b, x in enumerate(e, j+1))+2*(n-r)
        lead = (-1)**(n-r)*e[r-j-1]%3
        slots.append((h-1-loss, k, lead))
    slots.sort()
    assert slots[0][0] == 3**(j+1) and len(set(x[0] for x in slots)) == 3**q-1
    for prefix in words(j):
        rows = [rev(prefix+u)+[0] for u in words(q)]
        squared = [multiply(a, a) for a in rows]
        terms = [interpolate((row[t] for row in rows), q) for t in range(h)]
        squares = [interpolate((row[t] for row in squared), q) for t in range(h)]
        for s, k, lead in slots:
            assert next((i, a[k]) for i, a in enumerate(terms) if a[k]) == (h-1-s, lead)
            assert next((i, a[k]) for i, a in enumerate(squares) if a[k]) == (h-s, lead)
        active = slots[1:]

        def change(k, data):
            linear = sum(c*squares[h-s][k] for s, c in data)
            quad = sum(a*b*terms[h-s-t][k] for s, a in data for t, b in data if s+t <= h)
            return (-linear-quad)%3

        if n == 5:
            images = set()
            for digits in product(range(3), repeat=len(active)):
                data = [(s, c) for (s, _, _), c in zip(active, digits) if c]
                assert change(slots[0][1], data) == 0
                images.add(tuple(change(k, data) for _, k, _ in active))
            assert len(images) == 3**len(active)
        else:
            # Solve for a prescribed change in every nonconstant, nonsquare slot.
            data = []
            for s, k, c in active:
                data.append((s, (change(k, data)-k)*c%3))
            assert all(change(k, data) == k%3 for s, k, _ in active)
            assert change(slots[0][1], data) == 0
    print('trits', n, 'prefixes', 3**j, 'slots', len(active),
          'targets per prefix', 3**len(active) if n == 5 else 1)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use Python with assertions enabled')
    masks = transition()
    for n in range(3, 7):
        pair_test(n, masks)
    for n in (5, 6):
        trit_test(n)
