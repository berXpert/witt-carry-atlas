"""Audit both parities. Use an atlas directory and a target binary."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path
import os
import subprocess
import sys

from flags import project, report, word


def load(path, limit):
    A = [[(1, 4, 0, 0)]]
    zeros = []
    for n in range(1, limit+1):
        with (path / f'atlas{n}').open() as file:
            rows = [tuple(map(int, line.split())) for line in file]
        assert len(rows) == 3**n
        A.append(rows)
        for i, (x, h, p, q) in enumerate(A[n-1]):
            if i % 3 and x == h:
                z = rows[3*i][0]
                assert 2*z < 3*x
                zeros.append(Fraction(z, x))
            if n > 1:
                assert rows[3*i+1][0] == p and rows[3*i+2][0] == q
    print('zero edges checked at equal depth', len(zeros), 'max', max(zeros))
    return A


def window(A, n, i, j):
    lower = 10**10
    while n:
        cost = (9, 21, 27)[j % 3]*9**(j//3) if i % 3 else 3**(j+1)
        n -= 1
        i //= 3
        lower = min(lower, A[n][i][0]*cost)
        j += 1
    return min(lower, (9, 21, 27)[j % 3]*9**(j//3), 3**(j+1))


def scan(pool, binary, n, ties, jobs, audit):
    batches = defaultdict(list)
    for i in sorted(jobs):
        m, b, _ = ties[i]
        bound = m*(8 if audit else 3)
        cap = 64*((bound+63)//64)
        batches[cap].append(f'{i} {m} {b}\n')

    def run(task):
        cap, batch = task
        out = subprocess.check_output([binary, str(n), str(cap), str(int(audit))],
                                      input=''.join(batch), text=True)
        return [tuple(map(int, line.split())) for line in out.splitlines()]

    tasks = [(cap, batch[j:j+512]) for cap, batch in batches.items()
             for j in range(0, len(batch), 512)]
    result = {}
    for rows in pool.map(run, tasks):
        for i, *data in rows:
            assert i not in result and len(data) == 1+audit
            result[i] = tuple(data) if audit else data[0]
    assert result.keys() == set(jobs)
    return result


def classify(A, n, i, m, r, W):
    """Non-generated roots. Return class and initial common order."""
    if n <= 2:
        return 'initial', 13
    if i//3 % 3:
        assert m == 3*A[n-2][i//9][0]
        if not i//9 % 3 or i//27 % 3:
            assert W >= 6*m and r < 3*m
            return 'ordinary', 4*m+r
        assert 2*W == 9*m and m == 6*A[n-3][i//27][0]
        if 2*r == 5*m:
            return 'resonant', 13*m//2
        return 'short', min(4*m+r, 13*m//2)
    x, h, _, _ = A[n-2][i//9]
    assert m == 2*x and r <= 6*x
    if i//9 % 3:
        assert 3*h >= 4*x and h != 2*x
        if 3*h == 4*x:
            assert r < 5*x
            name = 'boundary'
        elif h < 2*x:
            assert r == 3*h
            name = 'between'
        else:
            assert r == 6*x
            name = 'above'
    else:
        d, e, _, _ = A[n-3][i//27]
        assert not (i//27 % 3 and 3*d == 4*e)
        name = 'zero'
    return name, 4*m+r


def solve(A, binary, pool, limit):
    prev, orders = {}, {}
    projected = set(), set()
    for n in range(2-limit%2, limit+1, 2):
        ties, initial, classes = {}, {}, {}
        for i, (m, e, p, q) in enumerate(A[n]):
            if not i % 3 or e != 2*m:
                continue
            b = 1 if p > q else 2
            r = max(p, q)
            assert min(p, q) == 2*m < r
            W = window(A, n, i, 0)
            assert W > 4*m and window(A, n, i, 1) >= 8*m and window(A, n, i, 2) >= 12*m
            ties[i] = m, b, r
            if i % 9 in (1, 2) and i//9 in prev:
                continue
            classes[i], initial[i] = classify(A, n, i, m, r, W)
        resonant = [i for i in classes if classes[i] == 'resonant']
        shifts = scan(pool, binary, n, ties, resonant, False)
        print(n, 'roots', len(classes), *sorted(Counter(classes.values()).items()))
        print(n, 'leading matches', sum(j > 0 for j in shifts.values()),
              'max shift', max(shifts.values(), default=0), flush=True)
        if shifts:
            print(n, 'shifts', *sorted(Counter(shifts.values()).items()))
            best = max(Fraction(j, ties[i][0]) for i, j in shifts.items())
            index = min(i for i, j in shifts.items() if j == best*ties[i][0])
            print(n, 'max shift/depth', best, word(n, index))
        new = {}
        for i, (m, b, r) in ties.items():
            if i in classes:
                f = g = initial[i]+shifts.get(i, 0)
                assert 6*m < f <= 7*m and (r < 3*m) == (f < 7*m)
            else:
                j = i//9
                a, c, _ = prev[j]
                u, v = orders[j]
                assert m == 2*a and b == i % 3
                assert r == (6*a if b == c else u)
                f, g = (14*a, 8*a+v) if b == c else (8*a+u, 14*a)
                assert min(f, g) == 7*m < max(f, g) < 8*m
            if n+2 < len(A):
                assert f == A[n+2][9*i+3-b][4-b], (n,i,m,b,r,f,g,classes.get(i))
            if n+4 < len(A):
                assert g == A[n+4][81*i+12*b][0]
            new[i] = f, g
        unequal = 0
        for j, (a, c, _) in prev.items():
            left, right = new[9*j+3-c], new[9*j+c]
            assert left[0] > left[1] == right[0] == 14*a < right[1]
            unequal += left[0] != right[1]
        high_f = sum(f > g for f, g in new.values())
        high_g = sum(f < g for f, g in new.values())
        assert high_f == high_g == len(prev)
        print(n, 'ties', len(ties), 'both seven', sum(f == g == 7*ties[i][0]
              for i, (f, g) in new.items()), 'high F G', high_f, high_g,
              'unequal flips', unequal, 'max', max(Fraction(max(f, g), ties[i][0])
              for i, (f, g) in new.items()), flush=True)
        if n == 11:
            projected = project(n, ties, new)
        if n == 12:
            assert (high_f, high_g, unequal) == (17126, 17126, 3660)
        if n == 13:
            assert (high_f, high_g, unequal) == (55194, 55194, 12532)
        prev, orders = ties, new
    return ties, orders, classes, shifts, projected


def audit(pool, binary, size, ties, orders, classes, shifts, flagged):
    # Include both sides of every reported discrepancy. Add each generated
    # depth and branch, each root class and sign, and every short-window shift.
    sample = {}
    for i, (m, b, _) in ties.items():
        if i in classes:
            key = (classes[i], b, shifts.get(i, 0))
        else:
            f, g = orders[i]
            key = ('generated', m, f > g)
        sample.setdefault(key, i)
    jobs = set(sample.values()) | flagged
    observations = scan(pool, binary, size, ties, jobs, True)
    for i, pair in observations.items():
        assert orders[i] == pair, (i, ties[i], orders[i], pair)
    print('direct endpoints', len(jobs), 'flagged', len(flagged), 'roots', len(jobs & classes.keys()))


def control(pool, binary, ties, orders, projected):
    raw, normalized = projected
    predicted, jobs = {}, {}
    for a in '12':
        for c in '012':
            for d in '12':
                word = '1222'+a+'1120'+c+'0'+d
                for v in [word, word.translate(str.maketrans('12', '21'))]:
                    i = int(v, 3)
                    m, b, _ = ties[i]
                    f, g = orders[i]
                    assert b == i % 3 and f == g
                    if c == '0':
                        assert m in (282, 290) and 2*f == 13*m
                    else:
                        assert m in (564, 580) and f == 4*m+1458
                    for t in (1, 2):
                        j = 9*i+t
                        jobs[j] = 2*m, t, (6*m if b == t else f)
                        predicted[j] = (14*m, 8*m+g) if b == t else (8*m+f, 14*m)
                        child = v+'0'+str(t)
                        assert child in raw and (child in normalized) == (c != '0')
    obs = scan(pool, binary, 14, jobs, jobs, True)
    assert len(obs) == len(raw) == 48 and len(normalized) == 32
    assert obs == predicted
    print('direct fourteen', len(obs), 'pairs', len(raw)//2, 'normalized', len(normalized)//2)


if __name__ == '__main__':
    if len(sys.argv) != 3 or not __debug__:
        raise SystemExit('Use python3 check.py ATLAS_DIRECTORY TARGET_BINARY with assertions')
    A = load(Path(sys.argv[1]), 13)
    binary = sys.argv[2]
    with ThreadPoolExecutor(int(os.getenv('JOBS', '4'))) as pool:
        for size in (12, 13):
            ties, orders, classes, shifts, projected = solve(A, binary, pool, size)
            flagged, observed = report(size, ties, orders)
            assert observed == projected
            forecast = project(size, ties, orders)
            audit(pool, binary, size, ties, orders, classes, shifts, flagged)
            if size == 12:
                control(pool, binary, ties, orders, forecast)
