"""Complete length-12 search and independent remeasurement of the violations."""
from collections import Counter
from pathlib import Path
from runpy import run_path
from subprocess import check_output
import sys

HERE = Path(__file__).resolve().parent
arc = run_path(str(HERE.parent / "arcs/check.py"))
power, first = arc["power"], arc["first"]


def measure(a, b, sign):
    d, alpha = first(a)
    e, beta = first(b)
    assert 7*e == 8*d
    width = min(len(a)-d, len(b)-e)
    u = power(a[d:d+width], 8, 3)
    v = power(b[e:e+width], 7, 3)
    j, c = first([y-sign*x for x, y in zip(u, v)])
    return d, e, alpha % 3, beta % 3, sign, j, c % 3


def scan(exe):
    raw = check_output([exe, "12", "90"], text=True)
    high, found = [], {}
    for line in raw.splitlines():
        word, *fields = line.split()
        if fields == ["high"]:
            high.append(word)
        else:
            data = tuple(map(int, fields))
            key = word, data[4]
            assert key not in found
            found[key] = data
    assert len(high) == len(set(high)) == 34424 and all(len(w) == 12 for w in high)
    assert not check_output([exe, "12", "216", "subset"],
                            input="\n".join(high)+"\n", text=True)
    return found


def verify(found, ghost):
    words = sorted({w for w, _ in found})
    assert len(words) == 112 and len(found) == 224
    jobs = "".join(f"{w} 730 2\n" for w in words)
    lines = check_output([ghost], input=jobs, text=True).splitlines()
    assert len(lines) == len(words)
    read = arc["ghost_reader"](440)
    counts = Counter()
    for w, line in zip(words, lines):
        a, b = (list(map(int, f)) for f in line.split())
        assert len(a) == len(b) == 731
        for sign in (1, 2):
            row = measure(a, b, sign)
            d, e, alpha, beta, _, j, c = row
            stored = found[w, sign]
            if 63*j <= d:
                assert stored == row
            else:
                assert stored == (*row[:5], d//63+1, 0)
                assert row == measure(*read(w), sign)
                assert d == 378 and e == 432 and j == 8
                assert a[d:d+9] == [alpha]+[0]*7+[(-alpha) % 3]
                assert b[e:e+9] == [beta]+[0]*8
                print(w, "lambda", arc["signed"](sign), "J", j, "I", 8*d+j,
                      "coefficient", arc["signed"](c))
            assert (j > 0) == (sign == beta)
            if j:
                counts[d, j] += 1
    print("d J count")
    for (d, j), count in sorted(counts.items()):
        print(d, j, count)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify(scan(sys.argv[1]), sys.argv[2])
