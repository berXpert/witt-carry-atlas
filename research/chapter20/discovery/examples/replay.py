"""Reproduce all Chapter 20 discovery claims, then run the large controls."""
from time import perf_counter

import numpy as np

from examples.chapter import partner, slopes
from examples.virtual import run
from wittdiscover import discover


def inspect(label, a):
    report = discover(a, verify="full", seed=35)
    assert report.status == "exact" and report.queries == a.shape[0]**2
    model = report.model
    print(f"{label:<18} {model.kind:<18} {report.fit_queries:7,} fit "
          f"{report.checked:10,} verify {model.slots:7,} slots")
    return model


def finite():
    print("All accepted finite controls checked exhaustively")
    for n in [81,243,729]:
        mat = partner(n)
        a = inspect(f"modular {n}", mat)
        c = inspect(f"Gram {n}", mat @ mat.T)
        assert len(c.rule.values) == {81:85,243:248,729:735}[n]
        assert (a @ a.T).rule == c.rule
    inspect("ordinary 81", partner(ordinary=True))
    reject = discover(partner(ordinary=True,gram=True), seed=35)
    assert reject.status == "rejected"
    print("ordinary Gram", reject.reason)
    for opposite in (False,True):
        s = slopes(length=5,depth=5,opposite=opposite)
        learned = inspect("two slopes" if opposite else "one slope", s)
        assert learned.kind == ("cross-tree" if opposite else "tree")
        vec = np.random.default_rng(58).integers(-50,51,size=1024)
        np.testing.assert_array_equal(learned @ vec, s @ vec)
        square = learned @ learned
        np.testing.assert_array_equal(square @ vec, s @ (s @ vec))
        for i,j in [(32,58), (35,58), (0,0), (1023,910)]:
            assert square[i,j] == sum(s[i,k]*s[k,j] for k in range(1024))
        print("  square", square.kind, len(square.rule.terms), "joint terms, entry (32,58)",
              square[32,58])
    # Changing an unqueried entry defeats a finite sample, even on this table.
    altered = partner()
    altered[32,58] = 1
    sampled = discover(altered, verify="sample", seed=35)
    exhaustive = discover(altered, verify="full", seed=35)
    assert sampled.model[32,58] == 0
    assert exhaustive.witness == (32,58,1,0)
    print("one changed cell", sampled.queries, "reads passed sample, rejected at read",
          exhaustive.queries, "witness", exhaustive.witness)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("leave Python assertions enabled")
    start = perf_counter()
    finite()
    run()
    print("elapsed", round(perf_counter()-start,3), "s")
