# D11 · Exact matched-input tests beyond the gap bounds

Base `2df05d3f62a8d3ff262150fc21216918a0a78989`,
`codex/astra-18-dual11`. [Forecast](prediction.md) committed as
`2feae5b` before the calculations. All lengths are exclusive.

**Each row has just two ways to meet the gap requirement.** Use a
[D10 triangle](../matrix10/README.md) whose cross coefficient is
divisible enough, or discard the other input row altogether and fit
a pair. The test works for all matched lengths from 0 to 378. The six
histories have **1,068 maximal requests**. Shortening a matched length
can destroy a fit, so the maximal requests alone do not describe the
feasible set.

## Data and question

Use IDs 0–5 in order $w=0^z$ followed by `2111e212211`, with e = 1,2
and z = 0,1,2 within each group. As in D10, project the first responses
after w21 and w212 modulo cubes, strip $t^{2430}$ and $t^{3888}$ and
use the basis $t,t^2$ over $R=\mathbf F_3[[u]]$, $u=t^3$.
Write the resulting input and target vectors as $x_i,y_i$.

At history i request lengths $a_i,b_i$ for rows 1,2 **on both sides**.
Seek one affine rule $Mx+c$ reproducing these targets, preserving the
degree filtration and independent of every unspecified input slot.
Its cross coefficients must have orders at least
$$
 d_1=\max(1,\max_i(a_i-b_i)),\qquad
 d_2=\max(0,\max_i(b_i-a_i)).
$$
These are also sufficient for independence, by multiplication of the
error ideals. Thus we may solve using the full observed lifts and
impose these two conditions separately. D10 places no further gap
restriction on the earlier argument when $-78\le a_i-b_i\le82$.

## Row theorem

Fix one target row, let X be the input in the same row, Z the other
input, Y this target, l its length vector and d the required cross
order. The equations are
$$
 Y_i=mX_i+nZ_i+c\pmod{u^{l_i}},\qquad n\in u^dR .
$$
All variables are series over the ternary field. For each of the
20 triangles, retain its full-fit row, its six lengths of agreement
and the order h of n. For each of the 15 pairs use the full **diagonal**
fit through them ($n=0$), its six lengths and h = 378 as a sentinel.
A length of agreement counts all coefficients before the first error,
capped at 378.

**Criterion.** The row is feasible exactly when some one of these
35 fits has lengths at least l coordinatewise and $h\ge d$.
Apply this separately to both rows and join their coefficients and
translations. The two fits need not use the same histories.

**Proof.** Sufficiency follows by evaluation. If there is a solution,
forget the extra divisibility for a moment. D10 supplies a full
triangle fit reaching l with cross coefficient $n_0$. If its order
is at least d, we are done. Otherwise, for the given solution n,
the difference $n_0-n$ has the same order as $n_0$. Thus
$\lambda=n_0/(n_0-n)$ belongs to R. Take the affine combination
$(1-\lambda)$ times the triangle rule plus $\lambda$ times the
given rule. It still meets every congruence and its cross coefficient
is zero. No intermediate adjustment of the cross coefficient is needed.

It remains to select a pair for this diagonal rule. The replay checks
that every difference $X_j-X_i$ is nonzero in the retained window
and that every pair slope $(Y_j-Y_i)/(X_j-X_i)$ is integral. Choose
i,j minimizing $v_{ij}-l_i-l_j$, where $v_{ij}$ is the order of
$X_j-X_i$. For any k the two affine interpolation weights on i,j
have orders $v_{jk}-v_{ij}$ and $v_{ik}-v_{ij}$. By minimality these
are at least $l_k-l_i$ and $l_k-l_j$. Consequently the discrepancy
between the full pair fit and the diagonal solution, evaluated at k,
has order at least $l_k$, even when a weight has negative order.
This proves the criterion. The argument uses lifts to R. Pair errors
in the replay occur strictly before quotient precision $378-v_{ij}$,
so the calculated limits do not depend on the lifts. The analogous
triangle bound is checked as in D10.

## Combining the rows

Write $(A,h)$ and $(B,k)$ for two selected fits, with length vectors
A and B. Their joint region consists of all $a\le A,b\le B$ with
$a-b\le h$ and $b-a\le k$ coordinatewise. It has a greatest element
$$
 a^*=\min(A,B+h),\qquad b^*=\min(B,A+k).
$$
Indeed these upper bounds follow by substitution and satisfy both
gap inequalities since h and k are nonnegative. Every feasible
request lies under the greatest element of its own region. Hence
the maximal elements of the union are obtained by comparing just
$35^2$ candidates. The replay finds them all distinct.

| Full fits used for the two rows | Candidates | Maximal |
|---|---:|---:|
| Triangle, triangle | 400 | 400 |
| Triangle, diagonal pair | 300 | 240 |
| Diagonal pair, triangle | 300 | 240 |
| Diagonal pair, diagonal pair | 225 | 188 |
| Total | 1225 | 1068 |

The forecast of fewer than 400 maxima failed. Matching the inputs
removes many asymmetric full-input requests, but it also permits
new maximal tradeoffs because shortening an input changes the rule
itself.

**A necessary diagonal fit.** In ID order take

| Row | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 378 | 166 | 166 | 85 | 84 | 84 |
| 2 | 378 | 82 | 82 | 378 | 82 | 82 |

The required orders are 84 and 293. Triangle 012 works for row 1.
No full triangle has the second cross order. Only diagonal pair 03
passes that row among the 35 choices. This request is maximal.

**A one-slot loss.** On histories 025 set lengths (378,296) and
leave all other histories unobserved. Triangle 025 meets both rows.
Shorten the second length at history 0 to 295. Row 1 still needs all
378 slots at 025 and now requires cross order 83. Its three full
observations force order 82 by D10. Thus the shorter request fails.
The loss comes from requiring the rule to work on arbitrary lifts.

## Replay and evidence

[Check](check.py) · [Expected output](expected.txt). From the repository root

```sh
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/witt-astra-18-dual11-fast
python3 research/chapter18/duality/matrix11/check.py /tmp/witt-astra-18-dual11-fast | diff -u research/chapter18/duality/matrix11/expected.txt -
```

The replay regenerates integer ghosts, computes all triangle and pair
limits, and compares all candidate maxima. It independently eliminates
the coefficient equations on 93 cases per row, including prescribed
cross orders just beyond those of the triangles, diagonal pair
boundaries, and the matched examples. Row 1 passes 38 and rejects 55.
Row 2 passes 39 and rejects 54. The classification uses the proof
above and D10, with finite data on the six histories only. These are
fixed-coordinate calculations, with no wider response bounds, formal
omission claim or new Lean theorem.
