"""Exact ternary Witt coefficient search. Python 3.10+, NumPy. No checkout required."""
import argparse
from collections import Counter
from itertools import combinations, product
import csv
import gzip
import hashlib
import io
import json
from math import prod, log2
from pathlib import Path
import numpy as np


def responses(n):
    """Return A[degree, word] in lexicographic word order, first digit slowest."""
    m = n + 1
    assert 1 <= n <= 7

    def visit(i, f, residuals):
        if i == m:
            yield f.astype(np.int8)
            return
        # Subtract all contributions of coordinate i before branching.
        # Slot zero is handled separately. The top t^(3^j) cancels.
        rem = residuals.copy()
        modulus = 3**(m+1-i)
        for j in range(i+1, m+1):
            assert len(f) * modulus**2 < 2**63
            square = np.convolve(f, f) % modulus
            f = np.convolve(square, f) % modulus
            h = residuals[j].copy()
            h[1:len(f)] -= 3**i * f[1:]
            rem[j] = h
        h = rem[i+1]
        assert h[-1] == 0 and not np.any(h % 3**(i+1))
        a = (h[:-1] // 3**(i+1)) % (modulus//3)
        for d in range(3 if i+1 < m else 1):
            a[0] = d
            yield from visit(i+1, a, rem)

    hs = [np.zeros(3**i+1, dtype=np.int64) for i in range(m+1)]
    for h in hs:
        h[-1] = 1
    table = np.stack(list(visit(0, np.array([1, 1], dtype=np.int64), hs))).T.copy()
    assert table.shape == (3**m, 3**n) and np.all(table[-1] == 2)
    return table


def balanced(A):
    third = A.shape[1] // 3
    return list(map(int, np.flatnonzero(((A == 0).sum(1) == third) &
                                        ((A == 1).sum(1) == third))))


def depth(a, n):
    for i in range(1, n+1):
        t = a.reshape(3**i, -1)
        if np.all(t == t[:, :1]):
            return i


def enumerate_core(A, n, candidates):
    """Uniformity DFS. A can be the original array sampled once per prefix."""
    def visit(s, code, rest):
        if len(s) == n:
            yield s
            return
        bins = 3**(len(s)+1)
        ok = []
        shifted = 3*code
        for d in rest:
            if np.all(np.bincount(shifted + A[d], minlength=bins) == 3**n//bins):
                ok.append(d)
        for i, d in enumerate(ok):
            if len(ok)-i < n-len(s):
                break
            yield from visit(s+(d,), shifted + A[d], ok[i+1:])
    yield from visit((), np.zeros(3**n, dtype=np.int64), candidates)


def factor(A, n, D):
    """Peel any forced single last reading, then solve the remaining core."""
    blocks = []
    for i in range(n, 0, -1):
        top = [d for d in D if D[d] == i]
        # A pair of depth-i probes in a solution would be jointly uniform.
        if any(np.all(np.bincount(3*A[k]+A[l], minlength=9) == 3**n//9)
               for k,l in combinations(top, 2)):
            break
        good = [(k,) for k in top if np.all(
            np.sort(A[k, ::3**(n-i)].reshape(-1, 3), axis=1) == [0, 1, 2])]
        assert good
        blocks.append(good)
    h = n - len(blocks)
    if h:
        low = [d for d in D if D[d] <= h]
        core = list(enumerate_core(A[:, ::3**(n-h)], h, low))
        blocks.append([tuple(sorted(s, key=lambda d: (-D[d], d))) for s in core])
    return blocks, h


def insert(B, a, b):
    """Insert a column into an echelon basis. Bits encode residues 1 and 2."""
    while a | b:
        k = (a | b).bit_length()
        if b >> (k-1):
            a, b = b, a
        if k not in B:
            B[k] = (a, b)
            return
        x, y = B[k]
        z, w = ~(a | b), ~(x | y)
        a, b = (a&w) | (z&y) | (b&x), (b&w) | (z&x) | (a&y)


def space(a, j):
    """Span of all suffix restrictions of one reading, as prefix functions."""
    B = {}
    for v in a.reshape(3**j, -1).T:
        pair = [int.from_bytes(np.packbits(v == d, bitorder='little'), 'little')
                for d in (1, 2)]
        insert(B, *pair)
        if len(B) == 3**j:
            break
    return B


def profiles(A, n, D, blocks):
    """Degree order is descending in depth, so high-only ranks are intermediate."""
    keys = {d for block in blocks for t in block for d in t}
    single = {d: [space(A[d], j) for j in range(1, n)] for d in keys}
    stack = [((), [{} for _ in range(n-1)])]
    for terms in product(*blocks):
        s = sum(terms, ())
        while stack[-1][0] != s[:len(stack[-1][0])]:
            stack.pop()
        while len(stack) <= n:
            t, bases = stack[-1]
            d = s[len(t)]
            out = []
            for j, (u, v) in enumerate(zip(bases, single[d]), 1):
                if len(u) < 3**j:
                    u = u.copy()
                    for pair in v.values():
                        insert(u, *pair)
                out.append(u)
            stack.append((t+(d,), out))
        ranks = tuple(map(len, stack[-1][1])) + (n,)
        sizes = [0]*n
        for d in s:
            sizes[D[d]-1] += 1
        h = n
        pieces = []
        for j in range(1, n):
            h -= sizes[j-1]
            dim = len(stack[h][1][j-1])
            overlap = n-h+dim-ranks[j-1]
            assert 0 <= overlap <= min(n-h, dim) and ranks[j-1] >= j+1
            pieces.append((h, dim, overlap))
        yield tuple(sorted(s)), ranks, pieces


def dense_rank(a):
    """Independent scalar pivot selection and dense elimination over F3."""
    a = a.copy()
    if a.shape[0] > a.shape[1]:
        a = a.T.copy()
    r = 0
    for j in range(a.shape[1]):
        idx = np.flatnonzero(a[r:, j])
        if len(idx):
            i = r + idx[0]
            v = a[i] * a[i, j] % 3
            a[i] = a[r]
            a[r] = v
            r += 1
            if r == len(a):
                break
            a[r:] = (a[r:] - a[r:, j, None]*v) % 3
    return r


def dense_cuts(A, s, n):
    rows = A[list(s)]
    assert len(set(map(bytes, rows.T))) == 3**n
    return tuple(dense_rank(rows.reshape(n, 3**j, -1).transpose(1, 0, 2)
                            .reshape(3**j, -1)) for j in range(1, n+1))


RELATIONS = {
    (156,209,228): (1,2,2,0,1,0),
    (156,211,225): (0,0,2,1,1,1),
    (156,212,228): (0,1,1,0,2,0),
    (157,208,225): (2,2,2,1,2,0),
}


def identities(A, n):
    if n == 2:
        x, y = np.arange(9)//3, np.arange(9)%3
        for d, f in {6: y*(-1+x+x*x), 13: x+y-1, 16: -1-y-x+x*x,
                     19: x-1, 20: x-1}.items():
            assert np.array_equal(A[d], f % 3)
    if n == 4:
        x = np.arange(9)//3
        for (a,b,c), coeff in RELATIONS.items():
            M = np.vstack([np.ones(9, dtype=int), x, A[c, ::9],
                           A[a].reshape(9, 3, 3)[:, :, 0].T])
            assert dense_rank(M) == 6 and np.array_equal(coeff @ M % 3, A[b, ::9])
    if n in (4, 5):
        # Detect all variable slopes among the indicated upper levels used below.
        for d, i in ([(204,3)] if n == 4 else [(472,5),(621,4)]):
            T = A[d, ::3**(n-i)].reshape(-1, 3)
            assert np.all(T.sum(axis=1)%3 == 0)
            assert set((T[:,1]-T[:,0])%3) == {1,2}


def solve(n, out, dense, plain, repo):
    A = responses(n)
    if repo is not None:
        from compare import compare
        compare(repo, A, n)
    identities(A, n)
    D = {k: depth(A[k], n) for k in balanced(A)}
    blocks, h = factor(A, n, D)
    canonical = tuple(sorted(3**(n+1)-3**i-2*(n+1-i) for i in range(1,n+1)))
    canon_rank = dense_cuts(A, canonical, n)
    counts, examples = Counter(), {}
    profiles_by_cut = [Counter() for _ in range(n-1)]
    tested = set() if plain else None
    cases = Counter()
    opt_small = []
    with gzip.GzipFile(str(out/f'sets-{n}.csv.gz'), 'wb', mtime=0) as stream, \
            io.TextIOWrapper(stream, encoding='ascii', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow([f'd{i+1}' for i in range(n)] + [f'r{i+1}' for i in range(n)])
        for s, r, pieces in profiles(A, n, D, blocks):
            if dense or r not in examples or s == canonical:
                assert r == dense_cuts(A, s, n)
            if plain:
                assert s not in tested
                tested.add(s)
            if s == canonical:
                assert r == canon_rank
            if n == 2 and r[0] == 2:
                opt_small.append(s)
            if n == 4:
                assert (r[1] == 8) == (204 in s)
                if r[1] == 6:
                    opt_small.append(s)
            if n == 5:
                assert (r[2] == 9) == (472 in s or 621 in s)
                cases[(int(472 in s),int(621 in s),r[2])] += 1
            for j,p in enumerate(pieces):
                profiles_by_cut[j][p] += 1
            counts[r] += 1
            examples.setdefault(r, s)
            writer.writerow(s+r)
    if n == 2:
        assert sorted(opt_small) == list(product([6,13],[19,20]))
    if n == 4:
        assert sorted(opt_small) == sorted(tuple(sorted(t+(d,))) for t in RELATIONS
                                         for d in [226,231,232])
    if plain:
        assert tested == set(enumerate_core(A, n, list(D)))
    total = sum(counts.values())
    assert total == prod(map(len,blocks))
    best = min(counts, key=prod)
    assert all(all(x <= y for x,y in zip(best,r)) for r in counts)
    print(n, len(D), [len(b) for b in blocks], total, best, counts[best],
          f'{log2(prod(best)):.9f}', flush=True)
    info = dict(n=n, response_sha256_word_major=hashlib.sha256(A.T.tobytes()).hexdigest(),
                balanced_depth=D, core_digits=h, block_sizes=list(map(len,blocks)),
                peeled_choices=[[t[0] for t in b] for b in blocks[:n-h]],
                valid=total, canonical=canonical, canonical_ranks=canon_rank,
                profiles=[dict(ranks=r, count=counts[r], product=prod(r), example=examples[r])
                          for r in sorted(counts, key=prod)],
                cuts=[[dict(high_count=k, high_rank=d, overlap=e, count=v)
                       for (k,d,e),v in sorted(c.items())] for c in profiles_by_cut],
                special_cases=[[*k,v] for k,v in sorted(cases.items())],
                small_optimizers=sorted(opt_small))
    (out/f'audit-{n}.json').write_text(json.dumps(info, indent=2)+'\n')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--digits', type=int, nargs='+', choices=range(1,8), default=list(range(1,6)))
    p.add_argument('--out', type=Path, default=Path('replay'))
    p.add_argument('--dense-through', type=int, default=0, help='dense audit of every set up to n')
    p.add_argument('--plain-through', type=int, default=0, help='also run unpeeled DFS up to n')
    p.add_argument('--repo-ranks', type=Path, help='optional trusted Chapter 16 ranks.py')
    args = p.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    print('n balanced block_sizes valid minimum_ranks minimizing_sets cost')
    for n in args.digits:
        solve(n, args.out, n <= args.dense_through, n <= args.plain_through, args.repo_ranks)
