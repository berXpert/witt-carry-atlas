# Two paths to vertex 397

Base `a875d05c47a8bc3bba4d6ae5f39afe0885dc42a8` · [Prior prediction](prediction.md)
at `11ff660` · [298 rows summarized](expected.txt) · [Extended search](../next/README.md)

**The graph records orders. Choosing a single path to a vertex can
discard the path with higher contact.** Take the two length-seven
words below. Both land at vertex 397 (zero-based) in the [archived
graph](../../../ternary/pairs/pairs243.txt). In each case the orders
are $(54,108)$ and the trigger is $+1$. Append `02110220011` or
`02110220022`. The final pair is $(10206,11664)$.

| Initial tie | $g=A+B$ through 72 | $E=B-A^2$ through 132 | Matching $J$ |
|---|---|---|---:|
| 1111112 | $-t^{54}$ | $t^{126}-t^{132}$ | 234 |
| 1212122 | $-t^{54}$ | $t^{126}+t^{132}$ | 240 |

The first row was the shortest representative selected by the
[previous traversal](../prefix/follow.txt). The second is one of
Astra Researcher's new witnesses. Here is why degree 132 matters.
The comparison predicted from the tie, after clearing the denominator
and reversing sign, is

$$
H=g^7+E^3+g^5 E.
$$

The terms at 378 cancel. At 396 the mixed term contributes $-1$,
and the cube contributes the coefficient of $E$ at 132.
Thus only the second row passes this test. Dividing by $g^3$
shifts 396 down to 234. The test through 234 alone cannot give 240.
The direct word calculation supplies that order.

## Which earlier ties reach equality?

Use one shortest path per tie as in cycle three. For each depth
$k$ divisible by three, multiply both responses by the leading sign
of B before computing g and E, so the trigger becomes positive.
With $a$ the original trigger digit and $b$ its opposite, append
`0baa0bb`, then either 0011 or 0022. Take $m=7k/3$.

| Initial discrepancy | Count | Matching result |
|---|---:|---|
| Order below m | 40 | $J<4k$ |
| Order above m | 226 | $J=4k$ |
| Order m, same leading sign as g | 11 | $J=4k$ |
| Order m, opposite sign | 2 | $4k<J<13k/3$ |
| Order m, opposite sign | 19 | $J=13k/3$ |

**The two readings alone are insufficient.** At `101100121` and
`101100212`, $k=78$ and E begins at 182 with coefficient $-1$.
The first nonzero term of H comes at $7k+12$, so $J=324$ instead
of 338. The normalized coefficients are $+1,-1$ respectively.
Among the 19 equalities, three are literally the construction
$(10)^n121$ before the directed suffix ($n=0,1,2$). Three more
replace the terminal 121 by 212. The other 13 include `12111`
and `21121`, with opposite normalized output coefficients.

## Replay and scope

From the root, using Python 3.9+, C++17 and GMP with assertions enabled,

```bash
bash research/chapter18/comparison/run.sh
bash research/chapter18/comparison/run.sh --direct
python3 -B research/chapter18/comparison/witness.py
```

[The first pass](check.py) compares the first term of $-H/g^3$
from the starting tie (raw cutoff $22k/3$) with the precursor
comparison at raw cutoff $41k$ through $13k/3$. All 298 agree
in degree and coefficient, including the 40 earlier failures
outside the prediction's assumption. Here $k\le120$. The detailed
rows give precursor, k, oriented sign of g, leading term of E,
category, prediction and measurement. The last column in the totals
records agreement. The direct option also computes the two final
responses through $216k+13k/3$ for each path and checks the matching
residual after dividing its coefficient by the sign of B.

[The Python replay](witness.py) uses the same defining ghost identities
with a different implementation. It checks both new signed words in
the second row through 11904, verifies the graph coincidence and
initial windows, and checks the stronger witness's precursor through
6560 inclusive. These are finite comparisons. They do not exhaust
paths to any vertex.

## All shortest paths to this vertex

After [freezing the follow-up](prediction.md) at `ad98760`,
[vertex.py](vertex.py) expanded every word up to the first level
containing vertex 397. Among all 22 length-seven paths, 11 yield
$J=216$, seven yield 234 and four yield 240. These four start with
`1212122`, `1212222`, `2121122` and `2121222`. The script evaluates
both completions directly through 11970. The [rows](vertex.txt)
list seed, leading sign of A, first term of E, its degree-132 trit,
and the excess with normalized coefficient. Both script modes run
this check. Longer paths remain open.
