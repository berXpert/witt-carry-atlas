# The first parent term lost after digit recovery

Base `0fe2294786c639faedcc27391ef48c581d814ca4` · [Prediction](../beyond10/prediction.md) · [Census](expected.txt) · [Ghost cases](witnesses.txt)

Fix the [cycle-nine child window](../orbits/README.md) at orders
$(486,972)$, with trigger s, g through 728 and E through 1244.
The digit and parent $B_{648}$ are already determined. We ask how far
the first parent response A is determined for **every** word.

| Meaning of recovery | Last guaranteed degree | First failure |
|---|---:|---:|
| Original word parameter, raw observations | 405 | 406 |
| Given parameter, after an unknown invertible substitution | 404 | 405 |
| Child orbit determines parent orbit | 404 | 405 |

These are inclusive cutoffs with g held fixed. One additional reading
$g_{729}$ suffices for $A_{405}$ in the observed parameter. Indeed
$sA_{405}=[E+g^2]_{1215}$, and the missing terms of that square are
$2g_{486}g_{729}$. The [Lean reconstruction](../formal9/README.md)
proves the common lower guarantee through 404.

## Three ways the lift can fail

* `11112112212` and `11212112212` have identical raw observations,
  ending digit 2 and the same parent A through 405. Their coefficients
  at 406 are 1 and 0.
* For `11112212121` both observed series have only even exponents in
  the window. Negating the parameter preserves the observations but
  reverses the nonzero parent coefficient at 405.
* `21122211211` and `22111111121` have equivalent child observations,
  both ending in 1. Their parent jets through 405 are
  $t^{324}+t^{396}+2t^{405}$ and $t^{324}+t^{396}$. These parents are
  inequivalent. Under $t\mapsto at+ct^2+\cdots$ only c can move either
  early term into 405, since $405-324=81$ and $405-396=9$ are the
  respective first allowed shifts. Their contributions cancel since
  $4+44=0$ in the field. The existing coefficient at 405 is multiplied
  by $a^{405}$ and cannot become zero.

[witnesses.py](witnesses.py) computes these examples by integer ghosts.
The last comparison uses the [orbit algorithm](../orbits/classify.py)
on E. All early g terms are individually invariant. For parent A the
same increasing-degree method minimizes its jet independently.
Comparing these minima tests whether child equivalence implies parent
equivalence. It does not require a common aligning substitution on
both parents and children.

## Coverage

[check.py](check.py) reads all 178,752 representative rows, including
the 133 leading-zero counts and 1,344 unit suffixes per count.
The [closure proof](../orbits/README.md#why-the-initial-zero-run-is-covered)
already retains parent A through 434. The optional `--parent` column
exports 324 through 414 without changing the precision requests.
The [source argument](../source9/README.md) extends coverage to all
lengths under its finite graph assumptions.

The raw partition has 6,374 keys, with 14 ambiguous at 406.
Two of 684 child orbits fail at 405. At 414 the largest raw fiber
has eight different first parent jets, and one child orbit has three
different parent orbits. These counts are outside Lean.

## Replay

From here with Python 3.9+, assertions enabled and C++17, run

~~~bash
set -eo pipefail
rows=$(mktemp)
python3 -B ../orbits/zeros.py --parent > "$rows"
python3 -B check.py "$rows" | diff -u expected.txt -
python3 -B witnesses.py | diff -u witnesses.txt -
~~~
