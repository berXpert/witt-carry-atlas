# RR29 · Which fourteen sites can cover E and M?

Base `0476aa402d502eb52f3b0d93436b436b4162e525`. At offset 36,
offset 45 and its zero-shift control, [RR28](../../rr28/README.md)
forces exactly fourteen sites on the equal-sign chart E and mixed
chart M together in any minimum. Grant all other observations for
this step. Whether the candidates still work with a minimum choice
on the opposite chart is tested in the [joint study](../README.md).

| Case | 4 E and 10 M | 8 E and 6 M | Total |
|---|---:|---:|---:|
| 36 and the 45 control, each | 18 | 3 | 21 |
| Actual 45 | 0 | 3 | 3 |

The [common list](common.txt) and [actual 45 list](shifted.txt)
use one sorted index set per line. Indices start at zero, with
lexicographically sorted E followed by lexicographically sorted M.
For the control set both final coordinates on E to zero before
sorting. The two common cases have identical supported spaces in
all degrees tested for selection, as verified by rank and inclusion.

## Completeness

Use the [RR28 dual test](../../rr28/review/README.md). The E
degree-three quotient and M degree-four quotient each have dimension
one. A preserving set must contain the support of a normalized dual
functional on each. At least six M sites are required, so only E
supports of size at most eight need testing. In the common case there
are 465 distinct such supports. At actual 45 there are nine. The
corresponding M limits are ten and six, respectively. Both yield
a single six-site support.

The [enumerator](complete.cpp) completes each union of supports in
all ways to size fourteen. It maintains ternary column ranks for the
two spaces of readings supported on the union of the charts, in
degrees one through four. The difference of these ranks can never
exceed its dimension on the full union, since restriction induces a
surjection. Each new column raises it by at most one. Discard a
branch whenever the remaining number of sites cannot close the gap
in some degree. At fourteen sites this condition tests equality in
every degree. Deduplicate masks reached through multiple supports.

The [checker](check.py) verifies that later supported quotients vanish
through saturation, rechecks each survivor with the RR28 row method
and compares both lists byte for byte. Degree zero has no nonzero
constant supported on the two charts. An exploratory enumeration
using Python rank tests also gave the same lists.

From this directory, with pipefail enabled and the RR28 regenerated
cuts in $cuts, run

```sh
python3 -B check.py "$cuts" | diff -u expected.txt -
```

The checker compiles its C++17 helper in a temporary directory.
