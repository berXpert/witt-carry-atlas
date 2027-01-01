"""Additional sign suffixes for bands.py, with precision in thirds of z."""

from collections import Counter

import pair_jets as p
import transverse as tv

# After the first sign, oriented to 1. Each entry specifies a suffix,
# an exclusive budget above the comparison order, and the polynomial.
# E gives both early and D phase 2. M gives D phase 2 only.
TESTS = {
    "finite": {
        "1111211212": (60, "E"),
        "1111221212": (60, "E"),
        "1112112212": (165, "M"),
        "1112121111": (60, "E"),
        "1112121211": (60, "E"),
        "1112122211": (60, "E"),
        "1121221121": (165, "M"),
        "1122111212": (60, "E"),
        "1122121212": (60, "E"),
        "1122222111": (60, "E"),
        "1122222211": (60, "E"),
        "1211211212": (60, "E"),
        "1211221212": (60, "E"),
        "1212112212": (165, "M"),
        "1212121111": (60, "E"),
        "1212121211": (60, "E"),
        "1212122211": (60, "E"),
        "1221221121": (165, "M"),
        "1222111212": (60, "E"),
        "1222121212": (60, "E"),
        "1222222111": (60, "E"),
        "1222222211": (60, "E"),
        "2221121121": (165, "E"),
        "2222121121": (165, "E"),
    },
    "outer": {
        "1112112212": (165, "M"),
        "1121221121": (165, "M"),
        "1212112212": (165, "M"),
        "1221221121": (165, "M"),
        "2221121121": (165, "E"),
        "2222121121": (165, "E"),
    },
    "contact": {
        "22211212": (90, "E"),
        "22221212": (90, "E"),
    },
    "tall": {
        "11121122112212": (1460, "M"),
        "11212211221121": (2108, "M"),
        "11212212111212": (650, "E"),
        "11212212112121": (650, "M"),
        "11212212121212": (650, "E"),
        "11212212122121": (650, "M"),
        "11212212222111": (218, "E"),
        "11212212222122": (218, "M"),
        "11212212222211": (218, "E"),
        "11212212222222": (218, "M"),
        "12121122112212": (1460, "M"),
        "12212211221121": (2108, "M"),
        "12212212111212": (650, "E"),
        "12212212112121": (650, "M"),
        "12212212121212": (650, "E"),
        "12212212122121": (650, "M"),
        "12212212222111": (218, "E"),
        "12212212222122": (218, "M"),
        "12212212222211": (218, "E"),
        "12212212222222": (218, "M"),
        "22122121211121": (11, "E"),
        "22122121211221": (11, "E"),
        "22122122211121": (11, "E"),
        "22122122211221": (11, "E"),
        "22122221221121": (83, "E"),
        "22122221221221": (83, "E"),
        "22122221222112": (245, "M"),
        "22122222221121": (155, "E"),
        "22122222221221": (155, "E"),
        "22122222222112": (461, "M"),
        "22211211221121": (1460, "E"),
        "22212121211212": (731, "E"),
        "22212121212121": (731, "M"),
        "22212121221212": (731, "E"),
        "22212121222121": (731, "M"),
        "22212122112212": (1946, "M"),
        "22212122121111": (488, "E"),
        "22212122121122": (488, "M"),
        "22212122121211": (488, "E"),
        "22212122121222": (488, "M"),
        "22212122122211": (164, "E"),
        "22221211221121": (1460, "E"),
        "22222121211212": (731, "E"),
        "22222121212121": (731, "M"),
        "22222121221212": (731, "E"),
        "22222121222121": (731, "M"),
        "22222122112212": (1946, "M"),
        "22222122121111": (488, "E"),
        "22222122121122": (488, "M"),
        "22222122121211": (488, "E"),
        "22222122121222": (488, "M"),
        "22222122122211": (164, "E"),
    },
}


def evaluate(kind, word, budget, method):
    n = len(word) // 2
    if kind == "tall":
        x, y, b = tv.evaluate(word, kind, budget)
    else:
        pairs = p.inputs(min(n, 4), "weak" if kind == "finite" else kind)
        for _ in range(4, n):
            pairs.append(
                (pairs[0][0] + p.z(9) + p.error(10), pairs[0][1] + p.error(18))
            )
        b = 1
        for a, c in zip(word[::2], word[1::2]):
            pairs, b = p.step(pairs, b, int(a), int(c), budget=budget)
        ((x, y),) = pairs
    d = x.v
    assert d == 6 * 3**n and b == (1 - sum(map(int, word[::2]))) % 3
    p.limit = 5 * d // 2 + budget
    E = (y - b * x**2).seal()
    if method == "E":
        return E, 5 * d // 2, d
    assert method == "M" and E.v >= 5 * d // 2
    p.limit = 5 * d + budget
    return (E**2 + x**5).seal(), 5 * d, d


def intervals(kind, word):
    if kind == "finite":
        yield 0, 2, False
        if word[2:6] != "1212":
            yield 2, 5, False
    elif kind == "tall":
        yield 0, 0, True
    else:
        yield 0, 3, kind == "outer"


def main():
    assert list(map(len, TESTS.values())) == [24, 6, 2, 52]
    assert set(TESTS["outer"]) <= set(TESTS["finite"])
    assert len(set().union(*TESTS.values())) == 78
    for kind, words in TESTS.items():
        counts = Counter()
        for word, (budget, method) in words.items():
            if kind == "tall":
                with p.collect_products():
                    values = evaluate(kind, word, budget, method)
            else:
                values = evaluate(kind, word, budget, method)
            for lo, hi, closed in intervals(kind, word):
                gap = tv.winner(*values, lo, hi, closed)
                assert gap, (kind, word, budget, method, lo, hi)
                counts[method] += 1
        print(kind, len(words), "suffixes", dict(counts), flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
