"""Scalar cut ranks for digitwise negation with explicit depth strata."""
from collections import Counter, defaultdict
from math import prod


def rank(words, j):
    rows = defaultdict(dict)
    for w in words:
        rows[w[:j]][w[j:]] = 1
    basis = {}
    for v in rows.values():
        while v:
            i = min(v)
            if i not in basis:
                basis[i] = v
                break
            u = basis[i]
            c = v[i]*u[i]  # 1 and 2 are their own inverses mod 3
            v = {k: x for k in v.keys() | u.keys() if (x := (v.get(k, 0)-c*u.get(k, 0)) % 3)}
    return len(basis)


def word(n, i):
    return ''.join(str(i//3**k % 3) for k in reversed(range(n)))


def report(n, ties, orders):
    neg = str.maketrans('12', '21')
    flags = defaultdict(list)
    types, examples = Counter(), {}
    latent = set()
    for i, (m, b, r) in ties.items():
        w = word(n, i)
        v = w.translate(neg)
        k = int(v, 3)
        assert k in ties
        if w > v:
            continue
        M, B, R = ties[k]
        f, g = orders[i]
        F, G = orders[k]
        rev = (2*m, b, r) != (2*M, 3-B, R)
        high = max(f, g) > 7*m
        assert high == (max(F, G) > 7*M)
        if high:
            assert (f > g) == (F > G)
        a, A = max(f, g), max(F, G)
        gap = high and a != A
        excess = high and a-7*m != A-7*M
        ratio = high and a*M != A*m
        if not high and not rev and a != A:
            print('silent root', w, v, (m,b,r,f,g), (M,B,R,F,G), flush=True)
            latent.update([i,k])
        if not (rev or gap or excess or ratio):
            continue
        assert w.startswith('122') and v.startswith('211')
        depth = 'matched' if m == M else 'unequal'
        side = ('F' if f > g else 'G') if high else 'root'
        key = (depth, side, int(rev), int(gap), int(excess), int(ratio))
        types[key] += 1
        examples.setdefault(key, (w, (m, b, r, f, g), (M, B, R, F, G)))
        for name, test in [('reversal', rev), ('gap', gap), ('excess', excess),
                           ('ratio', ratio), ('hidden', gap and not rev)]:
            if test:
                flags[name].extend([w, v])
                flags[name+' '+depth].extend([w, v])
    print('depth side reversal gap excess ratio count example (m beta r f g) and negative')
    for key in sorted(types):
        print(*key, types[key], *examples[key])
    print('flag pairs ranks')
    for name in sorted(flags):
        strings = flags[name]
        print(name, len(strings)//2, *(rank(strings, j) for j in range(1, n)))
    flagged = {int(w, 3) for values in flags.values() for w in values}
    return flagged | latent, (set(flags['gap']), set(flags['ratio']))


def cuts(strings, n):
    return tuple(rank(strings, j) for j in range(1, n))


def children(pair):
    w, m, b, f, g, M, F, G = pair
    return [
        (w+'0'+str(3-b), 2*m, 3-b, 8*m+f, 14*m, 2*M, 8*M+F, 14*M),
        (w+'0'+str(b), 2*m, b, 14*m, 8*m+g, 2*M, 14*M, 8*M+G),
    ]


def project(n, ties, orders):
    """Project from all ties at a fixed parent length, ignoring new roots."""
    neg = str.maketrans('12', '21')
    active = []
    full = []
    normalized, matched = defaultdict(list), defaultdict(list)
    examples = {}
    for i, (m, b, _) in ties.items():
        w = word(n, i)
        v = w.translate(neg)
        j = int(v, 3)
        M, B, _ = ties[j]
        assert b+B == 3
        if w > v or (m == M and orders[i] == orders[j]):
            continue
        active.append((w, m, b, *orders[i], M, *orders[j]))
        if m != M:
            full.extend([w, v])
        for kind, t, x, X in zip('FG', [3-b, b], orders[i], orders[j]):
            if m != M:
                # Sufficient to keep raw discrepancies on every constant path.
                assert (8*(m-M)+x-X)*(m-M) > 0, (w, m, M, x, X)
            if x*M != X*m:
                normalized[kind, t].append(w)
                normalized[kind, 3-t].append(v)
                if m == M:
                    matched[kind, t].append(w)
                    matched[kind, 3-t].append(v)
                else:
                    examples.setdefault(kind, (w, m, x, M, X))
    print('from', n, 'unequal parent pairs', len(full)//2)
    print('normalized class sizes', *sorted((key, len(rows)) for key, rows in normalized.items()))
    print('matched class sizes', *sorted((key, len(rows)) for key, rows in matched.items()))
    print('unequal normalized examples', *sorted(examples.items()))

    def narrow(classes, k):
        strings = set()
        for (kind, t), rows in classes.items():
            suffix = ''.join('0'+str(t if kind == 'G' or h % 2 == 0 else 3-t) for h in range(k))
            strings.update(w+suffix for w in rows)
        return strings

    broad = set(full)
    profiles = {}
    assert len(normalized) == 4 and len(matched) in (0, 4)
    for k in range(1, 6):
        active = [y for pair in active for y in children(pair)]
        raw, relative = set(), set()
        for w, m, b, f, g, M, F, G in active:
            v = w.translate(neg)
            a, A = max(f, g), max(F, G)
            if a != A:
                raw.update([w, v])
            if a*M != A*m:
                relative.update([w, v])
        broad = {w+block for w in broad for block in ('01', '02')}
        assert raw == narrow(matched, k) | broad
        assert relative == narrow(normalized, k)
        if k == 1:
            projected = raw, relative
        for name, strings, width in [('raw', raw, len(matched)+int(bool(full))), ('normalized', relative, 4)]:
            profile = cuts(sorted(strings), n+2*k)
            assert max(profile[n:]) <= width
            if n == 12:
                # Compare integer products without rounding logarithms.
                assert prod(profile) == 2**(7 if name == 'raw' else 4*k+3)
            if k >= (5 if width == 5 else 4):
                prev = profiles[name]
                assert profile == prev[:n+3]+(width, width)+prev[n+3:]
            profiles[name] = profile
            print('blocks', k, name, len(strings)//2, *profile)
    return projected
