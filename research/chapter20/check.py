"""Replay the four-trit order and interaction audit. Python 3.10+, stdlib only."""
import argparse
import csv
import itertools
import math
from collections import Counter
from fractions import Fraction
from pathlib import Path

N = range(81)
ALL = (1 << 81) - 1
TESTS = {"7000": (3, 15, 17, 25, 41, 46, 55, 56),
         "81": (2, 3, 4, 5, 19, 25, 32, 43)}


def rank(rows):
    """Row space over F3, incremental elimination by leading position."""
    pivots = {}
    for vector in rows:
        for column in range(len(vector)):
            value = vector[column]
            if value:
                if column not in pivots:
                    pivots[column] = [(value * v) % 3 for v in vector]
                    break
                vector = [(x - value * y) % 3 for x, y in zip(vector, pivots[column])]
    return len(pivots)


def seven_tests(matrix):
    """Can seven fixed partners in 2..80 separate all 81 rows?"""
    masks = [sum(row[i] << j for j, row in enumerate(matrix)) for i in N]

    def search(groups, start, slots):
        if not groups:
            return True
        if not slots:
            return False
        limit = 1 << (slots - 1)
        for i in range(start, 82 - slots):
            children = []
            for group in groups:
                yes = group & masks[i]
                no = group ^ yes
                if max(yes.bit_count(), no.bit_count()) > limit:
                    break
                if yes.bit_count() > 1:
                    children.append(yes)
                if no.bit_count() > 1:
                    children.append(no)
            else:
                if search(children, i + 1, slots - 1):
                    return True
        return False

    return search([ALL], 2, 7)


def interactions(data, minimal):
    result = {}
    for name, tests in TESTS.items():
        with (data / (name + ".csv")).open() as stream:
            rows = [list(map(int, row)) for row in csv.reader(stream)]
        assert len(rows) == 81 and rows == list(map(list, zip(*rows)))
        assert all(len(row) == 81 and set(row) <= {0, 1} for row in rows)
        assert len({tuple(row[i] for i in tests) for row in rows}) == 81
        assert len({tuple(row[i] for i in range(2, 81) if i % 3) for row in rows}) == 81
        r = 80 if name == "7000" else 57
        assert rank(rows) == r and rank([row + [1] for row in rows]) == r + 1
        assert not any(rows[0]) and rank([row[1:] for row in rows[1:]]) == r
        with (data / (name + "tree.csv")).open() as stream:
            header, *nodes = csv.reader(stream)
        tree = {p: (partner, leaf) for p, partner, leaf in nodes}
        visited = set()
        for number, row in enumerate(rows):
            prefix = ""
            while True:
                assert len(prefix) <= 7
                visited.add(prefix)
                partner, leaf = tree[prefix]
                if not partner:
                    assert int(leaf) == number
                    break
                assert not leaf and 2 <= int(partner) <= 80
                prefix += str(row[int(partner)])
        assert len(visited) == len(nodes) == 161 and max(map(len, visited)) == 7
        if minimal:
            assert not seven_tests(rows)
        print(name, "rank", r, "fixed", "8 optimal" if minimal else "8 suffice",
              "adaptive 7 optimal", flush=True)
        result[name] = rows
    return result


def order(data):
    with (data / "pairs.csv").open() as stream:
        header, *rows = csv.reader(stream)
    assert len(rows) == 81**2
    witnesses = {}
    up = [set() for _ in N]
    for (x, y), (a, b, ok, reverse, word, p, q) in zip(itertools.product(N, repeat=2), rows):
        assert (int(a), int(b)) == (x, y)
        assert reverse == rows[81*y+x][2]
        if ok == "1":
            assert not (word or p or q)
            up[x].add(y)
        else:
            assert ok == "0" and 1 <= len(word) <= 10 and set(word) <= set("012")
            assert Fraction(p) > 0 and (q == "fail" or Fraction(q) != Fraction(p))
            witnesses[x, y] = (word, p, q)
    assert all(x in up[x] and all(up[y] <= up[x] for y in up[x]) for x in N)
    classes = {}
    for x in N:
        classes.setdefault(frozenset(up[x]), []).append(x)
    members = {v[0]: v for v in classes.values()}
    strict = {a: (up[a] & members.keys()) - {a} for a in members}
    assert len(strict) == 54 and sum(map(len, strict.values())) == 565
    heights = {}
    covers = {}
    for a in sorted(strict, key=lambda k: -len(strict[k])):
        heights[a] = 1 + max((heights[b] for b in strict if a in strict[b]), default=-1)
        covers[a] = strict[a] - set().union(*(strict[b] for b in strict[a]))
    assert max(heights.values()) + 1 == 13 and sum(map(len, covers.values())) == 64
    assert covers[22] == {5, 16} and 22 in covers[4] and members[5] == [5, 7]
    assert members[35] == [35, 58] and covers[35] == {31} and members[31] == [31, 62]
    assert max(map(len, members.values())) == 7
    # Maximal elements witness width from below. Matching constructs a chain cover.
    match = {}
    def augment(a, seen):
        for b in strict[a] - seen:
            seen.add(b)
            if b not in match or augment(match[b], seen):
                match[b] = a
                return True
        return False
    assert sum(not v for v in strict.values()) == 19
    assert sum(augment(a, set()) for a in strict) == 54 - 19
    with (data / "classes.csv").open() as stream:
        header, *rows = csv.reader(stream)
    assert [int(r[0]) for r in rows] == list(members)
    with (data / "seeds.csv").open() as stream:
        header, *seeds = csv.reader(stream)
    assert len(seeds) == 81
    for rep, group, height, count, links in rows:
        a = int(rep)
        assert list(map(int, group.split())) == members[a] and int(height) == heights[a]
        assert set(map(int, links.split())) == covers[a]
        for x in members[a]:
            k, digits, d, e, label, stops, above, below = seeds[x]
            assert int(k) == x and digits == "".join(str(x // 3**j % 3) for j in range(4))
            assert int(label) == a and stops == count
            assert int(above) == len(up[x]) and int(below) == sum(x in u for u in up)
    cases = {(a, b): int(a*b in up[a]) + int(a*b in up[b])
             for a in range(2, 81) for b in range(a, 81) if a*b <= 80}
    assert Counter(cases.values()) == {2: 1, 1: 8, 0: 99} and cases[4, 4] == 2
    for h, count in enumerate([1, 11, 25, 33, 37, 37, 40, 41, 46, 52, 54]):
        eliminated = [0] * 81
        for (a, b), (word, _, _) in witnesses.items():
            if len(word) <= h:
                eliminated[a] |= 1 << b
        assert len(set(eliminated)) == count
    print("Depth 10 tables agree internally: 54 classes, 64 covers, height 13, width 19")
    return witnesses, seeds


def words(depth):
    for n in range(depth+1):
        yield from map("".join, itertools.product("012", repeat=n))


def records(path, width, depth):
    with path.open() as stream:
        for word, row in itertools.zip_longest(words(depth), stream):
            if row is None:
                return
            key, *values = row.split()
            assert word is not None and key == (word or "-") and len(values) == 2*width
            yield word, list(map(int, values))


def profiles(path, matrices, witnesses, seeds):
    base = [(int(s[2]), int(s[3])) for s in seeds]
    candidates, counts = [ALL]*81, [0]*81
    short = {}
    for n, (word, v) in enumerate(records(path, 81, 10), 1):
        if not word:
            assert list(zip(v[::2], v[1::2])) == base
        if len(word) <= 5:
            short[word] = v
        by_scale = {}
        for a, (d, e) in enumerate(base):
            u, t = v[2*a], v[2*a+1]
            assert u > 0 and t >= 0
            if d*t == e*u:
                g = math.gcd(d, u)
                by_scale[u//g, d//g] = by_scale.get((u//g, d//g), 0) | (1 << a)
                counts[a] += 1
        for label, mask in by_scale.items():
            todo = mask
            while todo:
                a = todo.bit_length() - 1
                todo ^= 1 << a
                lost = candidates[a] & ~mask
                candidates[a] &= mask
                while lost:
                    b = lost.bit_length() - 1
                    lost ^= 1 << b
                    scale = next((str(Fraction(*s)) for s, m in by_scale.items()
                                  if m >> b & 1), "fail")
                    assert witnesses.pop((a, b)) == (word, str(Fraction(*label)), scale)
    assert n in (364, 88573)
    if n == 88573:
        assert not witnesses and counts == [int(s[5]) for s in seeds]
        print("All 6,561 ordered comparisons, earliest witnesses and pass counts verified")
    for name, matrix in matrices.items():
        for digit, expected_rank in zip("12", (80, 80) if name == "7000" else (57, 59)):
            def pass_bit(x):
                hi, lo = divmod(x, 81)
                word = ""
                while hi:
                    word += str(hi % 3)
                    hi //= 3
                d, e = short[word][2*lo:2*lo+2]
                u, t = short[word+digit][2*lo:2*lo+2]
                return int(d*t == e*u)
            m = [[pass_bit(a*b if name == "7000" else a*b % 81) for b in N] for a in N]
            assert rank(m) == expected_rank and (digit != "1" or m == matrix)
            print(name, "digit", digit, "reconstructed scalar rank", expected_rank)


def square(path):
    passed4 = passed16 = 0
    first_extra = None
    for n, (word, (a, b, c, d)) in enumerate(records(path, 2, 12), 1):
        if not word:
            assert (a, b, c, d) == (5, 12, 6, 8)
        assert min(a, b, c, d) > 0
        if a*12 == b*5:
            assert c*8 == d*6 and a*6 == c*5, word
            passed4 += 1
        elif c*8 == d*6 and first_extra is None:
            first_extra = word
        passed16 += c*8 == d*6
    assert (n, passed4, passed16, first_extra) == (797161, 715043, 747179, "1212")
    print("4 <= 16 through depth 12, extra stops", passed16 - passed4)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Do not disable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(__file__).with_name("data"))
    parser.add_argument("--minimal", action="store_true", help="exclude seven fixed binary tests")
    parser.add_argument("--profiles", type=Path, help="output of census 5 4 or census 10 4")
    parser.add_argument("--square", type=Path, help="output of square 12 4")
    args = parser.parse_args()
    matrices = interactions(args.data, args.minimal)
    witnesses, seeds = order(args.data)
    if args.profiles:
        profiles(args.profiles, matrices, witnesses, seeds)
    if args.square:
        square(args.square)
