# D9 · One triangle for simultaneous matrix recovery

Base `4a3ef22d95360e1f5dc652f12b6bd0bc33feb470`,
`codex/astra-18-dual9`. [Forecast](prediction.md) committed as
`e6d3613` before the simultaneous tests. All cuts are exclusive.

**One triangle suffices even when every history requests a different
cut.** Choose it by weighting the input determinant order by the
number of observed slots. The two residue rows can use the same
triangle. For the six actual [D8](../matrix8/README.md) histories the
feasible cut vectors have exactly 20 componentwise maximal choices,
one for each triangle. All five-word sets and the full six-word set
have optimal common cut **4139**.

## Set-up

Use IDs 0–5 in order $0^z$ followed by `2111e212211`, e = 1,2
and z = 0,1,2 within each group. Use $X=A(w21)$ and $T=A(w212)$.
Project modulo cubes and strip $t^{2430},t^{3888}$ respectively,
as in D8. Denote the two vectors in the basis $t,t^2$ over
$R=\mathbf F_3[[u]]$, $u=t^3$, by $x_i,y_i$. We seek one affine
rule $y_i=Mx_i+b$ at the requested cuts, with $M_{12}(0)=0$.
Thus one matrix acts on all differences. The translation b is
common. These are actual word rows in a common parameter.

Request output cut $3888\le N_i\le5022$ and input cut $N_i-1458$
for history i. Each normalized vector then has row lengths
$$
 l_{ir}=\lceil (N_i-3888-r)/3\rceil,\qquad r=1,2.
$$
A missing point can be assigned 3888. The lengths differ by zero
or one, with row one longer if unequal. The filtration condition
on M makes each output independent of unobserved input slots.
Equivalently one can choose an anchor of largest cut and match
each difference from it to its own cut.

## Simultaneous extension theorem

Let $k_B$ be the u-order of the input determinant of triangle B,
using columns $(1,x_i)^t$. D8 verified that all 20 orders lie
between 2 and 5, and each triangle admits a filtered fit through
5022. For a quadruple Q let $h_Q$ be the smallest of its triangle
orders and $n_Q$ the first failure degree of a fresh fit. D8
computes $n_Q=4139$, except 4142 on 0123 and 0345 and 4145 on
1245. Define the error threshold for a point i outside B by
$$
 e_{Bi}=n_{B\cup\{i\}}-3(k_B-h_{B\cup\{i\}}).
$$
Set $e_{Bi}=5022$ inside B. D8's fixed triangle identity says
every full fit on B first misses an outside point at $e_{Bi}$.

The following three conditions are equivalent.

1. One filtered affine rule satisfies every requested cut.
2. For **every** quadruple Q,
   $\min_{i\in Q}\{N_i+3(k_{Q\setminus\{i\}}-h_Q)\}\le n_Q$.
3. Choose any triangle B minimizing
   $2k_B-\sum_{i\in B}(l_{i1}+l_{i2})$. Then $N_i\le e_{Bi}$
   for every i. Any full fit on this B works simultaneously.

**Proof.** The signed affine minors of Q, divided by $u^{h_Q}$,
give the [primitive relation](../matrix8/README.md#extension-criterion).
The coefficient on i has order $v_i=k_{Q\setminus\{i\}}-h_Q$.
Consequently any affine fit makes its target relation vanish
below $\min_i(N_i+3v_i)$. The first observed nonzero slot is
$n_Q$, giving condition 2.

Now choose B as in condition 3. For an outsider i and any
$j\in B$, put $Q=B\cup\{i\}$. Exchanging j for i cannot
improve the chosen score, so
$$
 2(v_j-v_i)\ge(l_{i1}-l_{j1})+(l_{i2}-l_{j2}).
$$
The two integers on the right differ by at most one. Hence
$v_j+l_{jr}\ge v_i+l_{ir}$ for **both** rows. At the residue
row of $n_Q$ this says the shifted observation from i ends
earliest, possibly tied. Condition 2 forces that row to omit
$n_Q$ at i, giving $N_i+3v_i\le n_Q$. Thus the full fit on
B reaches every requested cut. This proves 3, which implies 1.

This proof only uses the observed first failures and determinant
orders. It makes no assertion about unverified triangle fits on
larger word families. D8's common-parameter invariance preserves
both inputs to the test, so the same choices of B work after any
common invertible substitution with the fit transported.

## Consequences and example

* For uniform cuts on a given subset of at least four points,
  a minimum-order triangle within it suffices. The best cut is
  the minimum of $n_Q$ over its quadruples. Every five-point set
  contains a quadruple with $n_Q=4139$.
* The full feasible region is the union over the 20 triangles
  of the coordinatewise ranges $N_i\le e_{Bi}$. All 20 upper
  corners are incomparable since exactly the three points of B
  attain 5022. Thus there is no universally optimal fixed triangle.
  For all six at a common cut, the 20 existing full triangle fits
  reach 4130, 4133, 4136 or 4139 with counts 1, 2, 9 and 8.
* Exactly 013, 023, 034 and 035 attain each outside point's
  individual fresh optimum with the existing full fit.
  If refitting is allowed, ask each outsider i for $n_{B\cup\{i\}}$
  and all three old points for the largest of those requests.
  Sixteen choices of B succeed. The exceptions are 124, 125,
  145 and 245.

For example start at 124. Adding 5 alone reaches 4145, while 0 and
3 separately reach 4139. Asking for both outside cuts 4139 together
with 4145 on 1245 fails already on 0124. Its minimum order is 3
and the coefficient on 0 has order one. At degree 4139 the shifted
cut for 0 is 4142 and the others are at least 4145. The same
argument on 1234 bounds the cut for 3. Reducing both outside cuts
to **4136** is sufficient by the full 124 fit. This shows exactly
where combining separate optima fails.

## Replay and limits

[Code](check.py) · [Results](expected.txt) ·
[D8 determinant data and replay](../matrix8/README.md#replay-and-limits).
Run from the repository root.

```sh
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/witt-astra-18-dual9-fast
python3 research/chapter18/duality/matrix9/check.py /tmp/witt-astra-18-dual9-fast | diff -u research/chapter18/duality/matrix9/expected.txt -
```

Each triangle row lists its full-fit upper corner, the separate
requests, the selected triangle and joint feasibility. The script
reads D8's saved orders and errors, checks the four-point test
against the weighted choice on all $7^6=117649$ endpoint vectors
(83008 feasible), and independently solves 41 coefficient systems
on regenerated integer ghosts. The seven levels are all distinct
upper endpoints in the ranges, so rounding each cut upward to the
next level preserves membership. The algebraic proof covers the
actual unrounded choices. No formal omission, extra V precision
or new Lean theorem enters this comparison.
