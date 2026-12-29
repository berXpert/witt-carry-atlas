# D10 · When two residue rows need different triangles

Base `e18d176a9795d5b173f2e6bf485c0738c338355a`,
`codex/astra-18-dual10`. [Predictions](prediction.md) committed as
`1b7e1e0` before the checks. Use the six [D9](../matrix9/README.md)
actual histories in their fixed word parameter.

**One common triangle suffices whenever the signed row gaps across
histories have spread at most one.** The gaps can themselves be large.
Spread two already allows a feasible request for which no triangle
works on both rows. With full input data, independent output lengths
give 400 maximal requests, of which 20 have a common triangle.

## What is being extended

Number the words $0^z$ followed by `2111e212211` in order e = 1,2
and z = 0,1,2 within each group. As in D9, project A(w21) and A(w212)
modulo cubes, strip $t^{2430}$ and $t^{3888}$, and write the resulting
vectors $x_i,y_i$ in the basis $t,t^2$ over $R=\mathbf F_3[[u]]$,
$u=t^3$. Each row has 378 known coefficients. First use these full
inputs. History i requests output row r modulo $u^{l_{ir}}$, where
each length ranges independently from 0 to 378.

Seek one affine rule $y=Mx+b$ with $M_{12}(0)=0$ to preserve degree
order. Rows of this rule can be selected independently. A **common
triangle** means a single triple of histories fitted through 378
in both rows whose full fit also meets all requests. This is a
stronger requirement than existence of one matrix. We treat matching
input truncations separately below.

## Exact tests

For a triple B let $k_B$ be its affine input determinant order.
For a quadruple Q put $h_Q=\min_{B\subset Q}k_B$ over triples and
$v_{Qi}=k_{Q\setminus\{i\}}-h_Q$. Denote the u-order in row r of
the [D8 primitive output relation](../matrix8/README.md#extension-criterion)
by $n_{Qr}$. These are row indices starting at zero.

| Q | Row 1 | Row 2 |
|---|---:|---:|
| 0123, 0345 | 86 | 84 |
| 1245 | 87 | 85 |
| Other 12 | 84 | 83 |

For each row the exact threshold for a full triangle fit B at i is
$$
 e_{Bir}=\begin{cases}
 378 & i\in B,\\
 n_{Qr}-v_{Qi} & i\notin B,\quad Q=B\cup\{i\}.
 \end{cases}
$$
Indeed the primitive relation times the predictions sums to zero.
The error on i, multiplied by its primitive coefficient of order
$v_{Qi}$, gives the observed relation. D8 verifies integral filtered
fits for all triples. Their possible ambiguity starts at u-index
$378-k_B\ge373$, far beyond the relevant errors. The replay computes
the row orders separately from the regenerated words.

Write $S_r=\{B:l_{ir}\le e_{Bir}\text{ for all }i\}$. Then

* A matrix exists exactly when each $S_r$ is nonempty.
* A common full triangle exists exactly when $S_1\cap S_2$ is nonempty.
* A common **weighted minimizer** exists exactly when the minimum
  of the sum of $s_r(B)=k_B-\sum_{i\in B} l_{ir}$ equals the sum
  of their separate minima.

To prove the first claim, feasibility requires
$\min_{i\in Q}(l_{ir}+v_{Qi})\le n_{Qr}$ on every quadruple,
by applying the primitive relation. Any triangle minimizing $s_r$
passes the row tests when these inequalities hold. In fact exchanging
a member j for an outsider i shows
$l_{ir}+v_{Qi}\le l_{jr}+v_{Qj}$, so the required minimum occurs at i.
This puts the triangle in $S_r$. Conversely assemble the two successful
rows with their translations. The other two tests follow respectively
from the threshold formula and the equality condition for the sum.
Each row has 20 incomparable maximal vectors, since precisely its
three fitted histories receive 378. Taking the product gives the
400 maxima, with a common triangle exactly on the diagonal.

## Sharp spread bound

Set $d_i=l_{i1}-l_{i2}$. If $\max d_i-\min d_i\le1$, take B
minimizing $s_1+s_2$. For each exchange the two score increments
are integers differing by at most one, with nonnegative sum.
Both are therefore nonnegative. The preceding exchange proof works
for both rows. Moreover this B minimizes each score globally:
express any competing triangle in B coordinates using the three
affine columns. By Cramer's rule every nonzero entry in position
j of column i has order at least $l_{ir}-l_{jr}$ by the exchange
inequality (also true for retained columns). Expanding the determinant
gives the summed lower bound, exactly global minimality.

For a sharp example take these lengths in ID order.

| Row | 0 | 1 | 2 | 3 | 4 | 5 | Successful triangles |
|---|---:|---:|---:|---:|---:|---:|---|
| 1 | 84 | 84 | 84 | 81 | 85 | 81 | 024, 034, 035, 045, 345 |
| 2 | 83 | 84 | 83 | 80 | 83 | 80 | 012, 013, 015, 023, 123 |

The gaps are $(1,0,1,1,2,1)$. On 0124 only ID 1 realizes the
primitive minimum in row 1, and only ID 4 in row 2. Taking row 1
from 024 and row 2 from 012 succeeds. The two displayed lists are
disjoint even allowing the other histories as triangle members.
Increasing length 1 at ID 1 or length 2 at ID 4 by one violates
the respective relation. Subtracting ten from every length preserves
the disjoint weighted minimizers but makes every full triangle work.
Thus spread alone cannot decide a particular request, and a common
weighted minimizer is sufficient on feasible data but unnecessary.

## If the inputs are truncated too

Suppose the requested outputs must be determined for arbitrary lifts
of inputs with the *same* two lengths at each history. The exact extra
requirements are
$$
 \operatorname{ord}_u M_{12}\ge\max(1,\max_i d_i),\qquad
 \operatorname{ord}_u M_{21}\ge\max(0,-\min_i d_i).
$$
Vary the first omitted input coefficient in each lane to see necessity.
Multiplying the error ideals gives sufficiency. In the full triangle
tests simply reject any row whose off-diagonal valuation is too low.
The [recorded orders](expected.txt) are all below the ambiguity bound.

Over these six histories the minimum valuations among the 20 full
fits are 82 and 78 respectively. Thus throughout $-78\le d_i\le82$
the preceding full-input results apply unchanged, including the
spread-two example. These uniform bounds are sharp. On 025 require
378 in the first row and 295 in the second, leaving the other
histories unobserved. The first row forces order 82 but needs 83.
For the reverse test use 299 and 378, forcing order 78 but needing
79. In each case the fully requested row is fixed below 373 by the
triple determinant. Even spread zero on the observed triple does
not repair such loss of input precision.

Beyond these bounds the off-diagonal restriction may preclude the
full triangle fits used in the proof. For arbitrary row feasibility
the direct test in the replay is exact: anchor at the longest output
in that row, subtract it from every other history and solve the two
convolution coefficient systems with the forbidden multiplier slots
removed. The translation is restored from the anchor. The test does
not require full triangle interpolation.

## Replay and scope

[Check](check.py) · [Expected output](expected.txt). From the repository root

```sh
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/witt-astra-18-dual10-fast
python3 research/chapter18/duality/matrix10/check.py /tmp/witt-astra-18-dual10-fast | diff -u research/chapter18/duality/matrix10/expected.txt -
```

The replay regenerates all six rows, checks 20 triples and 15 primitive
order pairs, and compares direct equations at the sharp examples.
The numerical results are finite checks. Independent row truncation
is coordinate-dependent: substitution can mix the two lanes. No new
parameter invariance, word window or Lean theorem is asserted.
