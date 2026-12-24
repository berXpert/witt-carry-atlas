"""Make and validate the ternary five-digit search input. Usage: five.py FILE."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "baseline"))
from check_reconstruction import response
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "erasure"))
from coefficients import responses


def main(path):
    words = list(product(range(3), repeat=5))
    table = responses(3, 5)
    rows = [table[w] for w in words]
    assert len(rows) == 243 and all(len(row) == 729 for row in rows)
    for w, row in zip(words, rows):
        assert bytes(response(3, w)) == row
    assert all(r[0] == 0 and r[717:] == rows[0][717:] for r in rows)
    for j in range(0, 243, 3):
        assert len({r[485:] for r in rows[j:j+3]}) == 1

    def projections(S):
        return [len({bytes(r[d] for d in sub) for r in rows})
                for sub in combinations(S, len(S)-1)]

    upper = (716, 712, 696, 644, 484, 473, 638, 688)
    assert projections(upper) == [243]*8
    print("eight probes", upper, "deletion sizes", projections(upper))
    replacement = (716, 712, 692, 683, 644, 643, 484, 483)
    assert projections(replacement) == [243]*8
    print("prefix construction", replacement, "deletion sizes", projections(replacement))
    # Count true degrees including columns equivalent up to relabeling.
    cols = list(zip(*rows))
    balanced = [d for d in range(1, 717) if max(Counter(cols[d]).values()) == 81]
    assert len(balanced) == 58
    edges = {d: {e for e in balanced if d < e and
                 max(Counter(zip(cols[d], cols[e])).values()) == 27} for d in balanced}

    def cliques(taken, options):
        if len(taken) == 6:
            yield taken
        else:
            for d in sorted(options):
                yield from cliques(taken+(d,), options & edges[d])

    tested = 0
    for S in cliques((), set(balanced)):
        tested += 1
        assert min(projections(S)) < 243
    print("six-probe candidate cliques excluded", tested)
    # One byte per trit. Within each descending degree use lexicographic words.
    path.write_bytes(b''.join(bytes(cols[d]) for d in range(716, 0, -1)))
    print("PASS both ghost engines agree through degree 728 on 243 words")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Use assertions and specify one output path")
    main(Path(sys.argv[1]))
