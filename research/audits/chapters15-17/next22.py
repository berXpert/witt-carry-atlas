"""Stress-test the cycle-6 suffix comparison at 22 digits, using s14 only."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "chapter17" / "last"))
from select_stems import (add, beta, cube, derive, formal, identity, power,
                          seeds, state, sum_terms, tests)

LEFT, RIGHT = "11211211", "11221121"
D, END = 1944, 242027
FINAL = {"12021221212121", "12021221222121", "21021221212121", "21021221222121"}
RIVALS = {"12011121221122", "12011221221122", "21011121221122", "21011221221122"}


def digit_filter():
    stems = {p+"".join(t) for p in ("120", "210") for t in product("12", repeat=11)}
    eligible = {w for w in stems if beta(w) == 2}
    pool = {w for w in eligible if w[3] == "2"}
    pure = {w for w in pool if state(w)[1] == 1}
    for w in pool:
        g, weighted = 2, 0
        for p, q in zip(w[4::2], w[5::2]):
            g = (g-int(p)) % 3
            weighted += g*int(q)
        assert g == 2 and w[4::2].count("1") in (1, 4)
        assert (weighted % 3 == 1) == (w in pure)
    counts = [len(eligible), len(pool), len(pure)]
    pool = pure
    for i in range(3):
        pool = {w for w in pool if tests(w)[i] == 0}
        counts.append(len(pool))
    assert counts == [1344, 640, 224, 64, 28, 4] and pool == FINAL
    print("digit filter", counts, flush=True)
    return eligible, pure


def check(root, full):
    eligible, pure = digit_filter()
    wanted = eligible if full else FINAL | RIVALS
    # Both tails start with 11. After this pair the residue is 1.
    derive.K = END
    assert END*4//(3*D) == 165 and END*4//D == 497
    suffix = sum_terms(165, (1, formal(1, LEFT[2:])), (-1, formal(1, RIGHT[2:])))
    old = cube(identity(2, 1))
    seen, records, finalists = set(), {}, {}
    for w, a, b in seeds(root, 14):
        if w not in wanted:
            continue
        assert w not in seen and beta(w+LEFT) == 0 and beta(w+RIGHT) == 2
        seen.add(w)
        z = add(4*D, (1, b), (-2, power(a, 2, 4*D)))
        P = derive.pullback(w+"11", suffix, D)

        def evaluate(poly):
            return derive.evaluate(poly, a, z, D, (3*D, 4*D))

        delta = evaluate(P)
        residual = evaluate(sum_terms(497, (1, P), (1, old)))
        assert (residual == {236196: 2}) == (w in pure)
        changes = sorted(delta)
        assert len(changes) >= 4
        records[w] = changes[:4]
        if w in FINAL:
            finalists[w] = delta
        if w in FINAL | RIVALS:
            print(w, sorted(delta.items())[:5], flush=True)
        if w in RIVALS:
            expected = ([(236196, 1), (242010, 1), (242016, 1), (242022, 1), (242024, 2)]
                        if w.startswith("120") else
                        [(236196, 1), (240570, 2), (242010, 2), (242016, 1), (242022, 1)])
            assert sorted(delta.items())[:5] == expected
    assert seen == wanted
    for branch, fourth in [("120", 240516), ("210", 240588)]:
        u, v = [f for w, f in finalists.items() if w.startswith(branch)]
        assert sorted(u)[3] == sorted(v)[3] == fourth
        assert min(add(END+1, (1, u), (-1, v))) == 240624
    assert {w for w, ks in records.items() if ks[3] > 241785} == RIVALS
    print("fourth changes of register finalists", sorted(Counter(records[w][3] for w in FINAL).items()))
    for group, subset in [("passed h", pure & seen), ("other", seen-pure), ("all tested", seen)]:
        print(group, len(subset), [max(records[w][j] for w in subset) for j in range(4)])


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) not in (2, 3) or sys.argv[2:] not in ([], ["--all"]):
        raise SystemExit("Use python3 -B next22.py SEED_DIRECTORY [--all] with assertions enabled")
    check(Path(sys.argv[1]), "--all" in sys.argv)
