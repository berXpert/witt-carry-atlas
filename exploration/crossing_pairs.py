"""Check sign balance, the four unit-pair branches and the 5/3 order comparison.

Supply the power_tree 12 7 output and the built fast_suffix executable.
"""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from itertools import product
from pathlib import Path

from gap_counts import read_tree
from opposite_stems import frob, mul
from overflow08 import require
from two_units import ghosts, first


def flip(w):
    n = w.rfind('0')+1
    return w[:n]+str(3-int(w[n]))+w[n+1:]


def match(w):
    # Experimental matching of the two rise distributions, distinct from flip.
    n = w.rfind('0')+1
    return w[:n]+''.join(str(3-int(c)) if j == 0 or j%2 else c for j,c in enumerate(w[n:]))


def traps(d, length):
    return {v: (k, e) for v, k in d.items() if len(v) <= length and v.endswith(('1', '2'))
            and 3*k < 2*(e := min(d[v+'1'], d[v+'2'])) < 4*k}


def signs(exe, batch):
    rows = ghosts(exe, [(v, e, 2) for v, (k, e) in batch])
    result = {}
    for (v, (k, e)), (a, h) in zip(batch, rows):
        require(first(a)[0] == k and first(h)[0] == e, v)
        result[v] = (int(a[k]), int(h[e]))
    return result


def polynomial(exe, item):
    v, k, equal = item
    stop = 19*k//3 if equal else 17*k//3
    # Compute h^3 +/- a^5 through the strict cutoff, stripping degree 5k.
    a, h = next(ghosts(exe, [(v, 3*k, 2)]))
    n = stop-5*k
    x = list(map(int, a[k:k+n]))
    y = list(map(int, h[5*k//3:5*k//3+n]))
    x3 = frob(x, 3, n)
    a5 = mul(x3, mul(x, x, n), n)
    delta = [(a+(-b if equal else b)) % 3 for a,b in zip(frob(y,3,n), a5)]
    if equal:
        offset = 2*k//3
        correction = mul(x3, mul(x, y, n-offset), n-offset)
        for index, coeff in enumerate(correction, offset):
            delta[index] = (delta[index]-coeff) % 3
        z, r = next(ghosts(exe, [(v+'00', stop-1, 2)]))
        require(first(z)[0] == k and not r[:5*k].strip('0') and
                list(map(int, r[5*k:])) == delta, v)
    n = 2*k//3
    j = next((i for i,x in enumerate(delta[:n]) if x), n)
    return 5*k+j, (delta[j] if j < n else 0)


def compare_pair(exe, item):
    v, k = item
    a,h = next(ghosts(exe, [(v, 3*k, 2)]))
    x = list(map(int, a[k:2*k]))
    y = list(map(int, h[5*k//3:5*k//3+k]))
    x9 = frob(x, 9, k)
    x12 = mul(x9, frob(x,3,k), k)
    t1 = mul(x12, mul(y,y,k), k)
    t2 = mul(x12, mul(x,mul(x,y,k),k), k)
    t3 = mul(x9, mul(frob(y,3,k),y,k), k)
    tails = ['', '11','12','21','22']
    rows = ghosts(exe, [(v+t+'00', (16*k-1 if t else 16*k//3-1), 2) for t in tails])
    base = frob(list(map(int,next(rows)[1][5*k:])),3,k)
    for t, (_, w) in zip(tails[1:],rows):
        i,c = map(int,t)
        expected = base.copy()
        for j in range(k-k//3):
            expected[j+k//3] -= c*t1[j]
        for j in range(k-2*k//3):
            expected[j+2*k//3] -= i*c*t2[j]+t3[j]
        require([x%3 for x in expected] == list(map(int,w[15*k:])), v,t)
    return 1


def audit(d, length, exe, pool):
    t = traps(d, length)
    # A strict rise of this size at a unit-ending zero edge is
    # necessary for an exceptional step. Check all sampled prefixes.
    require(all(2*d[v+'0'] < 3*k for v,k in d.items()
                if len(v) < length and v.endswith(('1','2'))))
    items = list(t.items())
    signs_by_word = {}
    for result in pool.map(lambda b: signs(exe, b), [items[i:i+32] for i in range(0,len(items),32)]):
        signs_by_word.update(result)
    cases = {}
    for v, (k,e) in t.items():
        w = flip(v)
        require(w != v and flip(w) == v and t.get(w) == (k,e), v)
        a, b = signs_by_word[v]
        c, h = signs_by_word[w]
        require((a == b) != (c == h), v)
        require((a == c, b == h) == ((len(v)-1-v.rfind('0')) % 2 == 0,
                                     (len(v)-1-v.rfind('0')) % 2 == 1), v)
        if 3*e == 5*k:
            cases[v] = (k, a == b)
    print('trapped, 5/3, equal', len(t), len(cases), sum(eq for k,eq in cases.values()),flush=True)
    tests = [(v,k,eq) for v,(k,eq) in cases.items()]
    results = dict(zip(cases, pool.map(lambda x: polynomial(exe, x), tests)))
    small, all_ratios, split, mismatch = Counter(), Counter(), Counter(), Counter()
    for v,(k,eq) in cases.items():
        if not eq:
            continue
        e2, beta = results[v]
        require(beta and 5*k < e2 < 7*k, v, e2)
        all_ratios[Fraction(e2,k)] += 1
        if len(v) <= 7:
            small[Fraction(e2,k)] += 1
        w = match(v)
        require(cases.get(w) == (k,False), v, w)
        if results[w][0] != e2:
            mismatch[len(v)] += 1
            if v == '111112012':
                print('comparison', v, w, k, e2, results[w][0])
        if len(v)+2 > length:
            continue
        values = []
        for i,c in product('12',repeat=2):
            child = v+i+c
            require(cases[child] == (3*k, True), child)
            order, sign = results[child]
            values.append(order)
            if 9*e2 < 46*k:
                require((order,sign) == (3*e2,beta), child)
            elif 9*e2 > 46*k:
                require((order,sign) == (46*k//3,3-int(c)), child)
            elif int(c) != beta:
                require((order,sign) == (46*k//3,(beta-int(c))%3), child)
            else:
                require(3*order > 46*k, child)
        require(sum(3*y > 47*k for y in values) <= 1, v,values)
        split[sum(3*y > 47*k for y in values)] += 1
    parents = [(v,k) for v,(k,eq) in cases.items() if eq and len(v)+2 <= length]
    print('polynomial groups', sum(pool.map(lambda x: compare_pair(exe,x),parents)))
    if length == 11:
        require(len(t) == 10592 and len(cases) == 3360 and sum(all_ratios.values()) == 1680)
        require(split == {0:176,1:52} and mismatch == {9:9,10:10,11:71})
    print('small counts', {str(x):n for x,n in sorted(small.items())})
    print('maximum e2/k',max(all_ratios),'distinct',len(all_ratios))
    print('groups by number beyond 47/9',dict(split))
    print('failed stronger matches by length',dict(sorted(mismatch.items())))


if __name__ == '__main__':
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('tree',type=Path)
    cli.add_argument('ghost',type=Path)
    cli.add_argument('--length',type=int,choices=range(7,12),default=9)
    cli.add_argument('--jobs',type=int,default=1)
    args = cli.parse_args()
    with ThreadPoolExecutor(args.jobs) as pool:
        audit(read_tree(args.tree),args.length,args.ghost.resolve(),pool)
