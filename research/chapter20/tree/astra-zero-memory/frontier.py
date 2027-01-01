"""Compare the new sufficient language with the old graph and the 70 controls.

No edges from the old graph are inserted. Optionally compare the two-place
census with the supplied replay JSON. The bundled scripts are never executed.
"""

import argparse
import json
from collections import Counter
from hashlib import sha1
from itertools import product
from pathlib import Path
from zipfile import ZipFile

import numpy as np

from certificate import graph, minimize, unit, walk

BLOB = "4e7e2eb5ccf4d382018fd1a48ff948411ac02075"
REPRESENTATIVES = {
    "101201022": 1000,
    "101202011": 1000,
    "1010220011": 1320,
    "1010220022": 1320,
    "110101111": 1200,
    "110101112": 1200,
    "1012010110": 1000,
    "1012020220": 1000,
    "110101222": 1540,
    "110102111": 1540,
    "120101222": 1300,
    "120102111": 1280,
    "1010121011": 1520,
    "1010211022": 1560,
    "1010102211": 960,
    "1010102212": 960,
}


def controls(old, new):
    shortest = set()
    for n in range(9):
        for w in product("012", repeat=n):
            w = "".join(w)
            state = walk(old, w)
            if state in (470, 472):
                assert n == 8
                shortest.add(w + ("2" if state == 470 else "1"))
    words = set(REPRESENTATIVES) | shortest
    assert len(shortest) == 56 and len(words) == 70
    assert all(walk(old, w[:-1]) >= 0 and walk(old, w) == -1 for w in words)
    assert all(walk(new, w) >= 0 for w in words | {"1011111111"})
    print("all 70 controls and 1011111111 accepted")
    return words, shortest


def check_table(words, shortest, path, archive):
    extra = {
        "1011111111": 276,
        "110210122011": 704,
        "110220122011": 708,
        "101022222222": 567,
    }
    requested = words | set(extra)
    prefixes = {w[:i] for w in requested for i in range(1, len(w) + 1)}
    data = {}
    with path.open() as f:
        for line in f:
            w, d, e = line.split()
            if w in prefixes:
                data[w] = int(d), int(e)
                assert 4 * int(d) == 5 * int(e) > 0
            if len(w) > 12:
                break
    assert set(data) == prefixes
    for w, d in REPRESENTATIVES.items():
        assert data[w][0] == d
    for w, f in extra.items():
        assert data[w] == (10 * f, 8 * f)
    assert Counter(data[w][0] for w in shortest) == {
        1000: 8,
        1120: 4,
        1140: 4,
        1340: 8,
        1500: 32,
    }
    if archive:
        with ZipFile(archive) as f:
            supplied = json.loads(f.read("frontier-all-controls.json"))["words"]
        assert set(supplied) == words
        for w, record in supplied.items():
            assert [data[w[:i]] for i in range(1, len(w) + 1)] == list(
                zip(record["D"], record["E"])
            )
        print("all supplied prefixes agree")
    print("raw orders and multiplicities verified")


def comparison(old, new, extended=False, refined=False, deeper=False, bands=False):
    """Product search on old prefixes. New sink remains absorbing."""
    start = (0, 0)
    paths = {start: ""}
    queue = [start]
    first = None
    tests = {}
    for s, t in queue:
        for a, u in enumerate(old[s]):
            v = new[t][a] if t >= 0 else -1
            if u < 0:
                if s in (470, 472):
                    tests.setdefault((s, t, v), paths[s, t] + str(a))
            elif (u, v) not in paths:
                paths[u, v] = paths[s, t] + str(a)
                queue.append((u, v))
                if v < 0 and first is None:
                    first = paths[u, v]
    remaining = [w for (_, t, v), w in tests.items() if t >= 0 and v < 0]
    print("reachable product", len(queue), "first old-only", first)
    print("470/472 on common paths, remaining pairs", remaining)
    if bands:
        assert len(queue) == 433470 and first == "1211221201101211221121"
        assert set(remaining) == {"110012220210122011", "110012220210211022"}
        return
    if deeper:
        assert len(queue) == 433303 and first == "1211221201101211221121"
        assert set(remaining) == {"110011111211212022", "110011112121111011"}
        return
    if refined:
        assert len(queue) == 432759 and first == "1211221201101211221121"
        assert set(remaining) == {"1221110210122011", "1221110210211022"}
        return
    if extended:
        assert len(queue) == 432265 and first == "1211221201101211221121"
        assert set(remaining) == {"1221110210122011", "1221110210211022"}
        return
    assert len(queue) == 383488 and first == "1211221201101211221121"
    assert set(remaining) == {"12220210122011", "12220210211022"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--actual", type=Path)
    parser.add_argument(
        "--archive", type=Path, help="optional external zip, with --actual"
    )
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--bands", action="store_true", help="compare with bands.py")
    choice.add_argument("--deeper", action="store_true", help="compare with deeper.py")
    choice.add_argument(
        "--refined", action="store_true", help="compare with refinement.py"
    )
    choice.add_argument(
        "--extended", action="store_true", help="compare with continuation.py"
    )
    args = parser.parse_args()
    if args.archive and not args.actual:
        parser.error("--archive needs --actual")
    path = Path(__file__).resolve().parents[1] / "replay/latest.npz"
    raw = path.read_bytes()
    assert sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest() == BLOB
    with np.load(path) as data:
        old = data["A"].tolist()
        assert int(data["z"]) == 0 and len(old) == 189328
    if args.bands:
        from bands import blocks
        from continuation import digit_graph

        new = minimize(digit_graph(blocks()[1])[1])
    elif args.deeper:
        from continuation import digit_graph
        from deeper import blocks

        new = minimize(digit_graph(blocks()[1])[1])
    elif args.refined:
        from continuation import digit_graph
        from refinement import blocks

        new = minimize(digit_graph(blocks()[1])[1])
    elif args.extended:
        from continuation import blocks, digit_graph

        new = minimize(digit_graph(blocks()[1])[1])
    else:
        new = minimize(unit(graph()[1]))
    words, shortest = controls(old, new)
    if args.actual:
        check_table(words, shortest, args.actual, args.archive)
    comparison(old, new, args.extended, args.refined, args.deeper, args.bands)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions to run this comparison")
    main()
