"""Exhaustive individual-coefficient tests. All degrees are distinct."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

from coefficients import indices, responses

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "baseline"))
from check_reconstruction import response as baseline


def cover(masks, target, budget):
    """Find a cover by at most budget masks, in decreasing marginal size."""
    if not target:
        return ()
    if not budget:
        return None
    options = sorted(masks, key=lambda x: (target & x).bit_count(), reverse=True)
    for j, x in enumerate(options):
        if budget*(target & x).bit_count() < target.bit_count():
            break
        answer = cover(options[j+1:], target & ~x, budget-1)
        if answer is not None:
            return (x,)+answer
    return None


def extra(p, m, words, pivots):
    """Minimum extension, checking every pair at pivot distance one."""
    by_value = {tuple(f[d] for d in pivots): f for f in words.values()}
    assert len(by_value) == p**m
    edges = [(f, by_value[a[:i]+(b,)+a[i+1:]])
             for a, f in by_value.items() for i in range(m) for b in range(a[i])]
    assert len(edges) == p**m*m*(p-1)//2
    target = (1 << len(edges))-1
    masks = {}
    for d in range(1, pivots[0]):
        if d in pivots:
            continue
        mask = sum((f[d] != g[d]) << j for j, (f, g) in enumerate(edges))
        masks[mask] = d
    union = 0
    for x in masks:
        union |= x
    if union != target:
        f, g = edges[(target ^ union).bit_length()-1]
        assert sum(x != y for x, y in zip(f, g)) == 1
        return None
    for k in range(1, m+1):
        answer = cover(list(masks), target, k)
        if answer:
            return tuple(sorted(masks[x] for x in answer))
    raise AssertionError("increase search budget")


def optimal(p, m, words, pivots):
    """Search all (m+1)-sets via balanced columns and pairwise independence."""
    def canonical(column):
        seen = {}
        return bytes(seen.setdefault(x, len(seen)) for x in column)

    columns = {}
    for d in range(1, pivots[0]+1):
        col = canonical(f[d] for f in words.values())
        if max(Counter(col).values()) == p**(m-1):
            columns[col] = d
    graph = {col: set() for col in columns}
    for x, y in combinations(columns, 2):
        if max(Counter(zip(x, y)).values()) == p**(m-2):
            graph[x].add(y)
            graph[y].add(x)

    def extend(chosen, possible):
        if len(chosen) == m+1:
            return tuple(columns[x] for x in chosen)
        while len(chosen)+len(possible) >= m+1:
            x, possible = possible[0], possible[1:]
            group = chosen+[x]
            if len(group) >= m and any(len(set(zip(*subset))) != p**m
                                       for subset in combinations(group, m)):
                continue
            result = extend(group, [y for y in possible if y in graph[x]])
            if result:
                return result

    return len(columns), sum(map(len, graph.values()))//2, extend([], list(columns))


def robust(words, probes):
    assert len(set(probes)) == len(probes)
    for erased in probes:
        observed = {bytes(f[x] for x in probes if x != erased) for f in words.values()}
        if len(observed) != len(words):
            return False
    return True


def show(probes):
    return ",".join(map(str, probes)) if probes else "-"


def run(p, m):
    words = responses(p, m)
    if (p, m) in ((2, 3), (3, 2), (5, 2), (7, 2)):
        assert all(bytes(baseline(p, w)) == f for w, f in words.items())
    pivots = indices(p, m)
    addition = extra(p, m, words, pivots)
    if addition:
        assert robust(words, pivots+addition)
    if m == 1:
        print(p, m, show(pivots), show(addition), ".", ".",
              show(pivots+addition) if addition else "-", flush=True)
        return
    count, edges, witness = optimal(p, m, words, pivots)
    if witness:
        assert robust(words, witness)
    if (p, m) == (3, 2):
        assert robust(words, (11, 14, 20))
        for (a, b), f in words.items():
            assert f[20] == (a-1) % 3 and (f[11]+f[14]) % 3 == (a+1) % 3
        for d, (x, y) in {6: ((0,0),(1,0)), 11: ((0,0),(1,0)), 15: ((0,0),(1,0)),
                          13: ((1,0),(2,2)), 14: ((1,0),(2,2))}.items():
            assert words[x][16] == words[y][16] and words[x][d] == words[y][d]
        # For each degree that separates the last digit, find a failure
        # when degree 20 is erased.
        last = []
        for d in range(1, 17):
            if all(len({words[a, b][d] for b in range(3)}) == 3 for a in range(3)):
                last.append(d)
                if d != 16:
                    assert not robust(words, (20, d, 16))
        assert last == [6, 11, 13, 14, 15, 16]
    print(p, m, show(pivots), show(addition), count, edges, show(witness), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print("p m pivots minimum_addition balanced_classes edges optimal_set")
    for prime, maximum in [(2, 7), (3, 5), (5, 3), (7, 2), (11, 2)]:
        for length in range(1, maximum+1):
            run(prime, length)
