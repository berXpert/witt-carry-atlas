# D13 · All repair supports and a two-pivot test

Base `02c0e2987b8cc39ab805d637f542d2e7919d08d1`,
`codex/astra-18-dual13`. [Forecast](prediction.md) committed as
`b655934` before the tests. All lengths exclude the upper endpoint.

**One loss admits at most four one-slot repairs.** For either failing
row, any prescribed set of up to two alternatives to the same-history
repair occurs. Three alternatives occur on only 4 of the 60 possible
supports for row 1 and on 54 for row 2. With independent cuts, two
weighted equations reduce the [D12](../matrix12/README.md) minor
test to at most five residual checks.

## Domain and notation

Keep D12's actual histories, numbered 0–5 in order $0^z$ followed
by `2111e212211`, e = 1,2 and z = 0,1,2 within each group.
Project the first responses after 21 and 212 modulo cubes, strip
$t^{2430},t^{3888}$ and use the basis $t,t^2$ over
$R=\mathbf F_3[[u]]$, $u=t^3$. The affine matrix must respect
the degree filtration and work on arbitrary lifts of the requested
inputs. Each row has 378 slots.

For matched cuts write a for the lengths of the row initially
shortened at i, b for those of the **failing row**. Let $H(b)$
be the maximum cross-coefficient order in the failing row, with
378 representing a diagonal fit. Use the [D11](../matrix11/README.md)
triangle and pair fits. A loss requires $b_i-a_i=H(b)=h<378$.
By D12 the second shortening must be in b. It always works at i.
At $j\ne i$ it must allow a diagonal fit on $b-e_j$ and keep
the other row admissible.

## Why only three alternatives

For any triple T and $j\in T$ put $p_j(T)$ equal to the first
error index at j of the diagonal fit through the other two histories.
This is the corresponding [pair limit](../matrix11/expected.txt).
Call T violated when $b_j>p_j(T)$ for all three j.

A diagonal fit exists exactly when no triple is violated. To see
necessity, let X be the same-row input. The signed pair differences
$X_k-X_l$ give an affine relation on T. On the target its order
is $p_j(T)+\operatorname{ord}(X_k-X_l)$ for every j. A violated
triple would require strictly higher order. For sufficiency choose a
pair k,l minimizing $\operatorname{ord}(X_k-X_l)-b_k-b_l$.
In every triple with this pair, the remaining j minimizes
$b_j+\operatorname{ord}(X_k-X_l)$ among the three terms. Thus
absence of violation gives $b_j\le p_j(T)$. All pair slopes are
integral by the D11 checks.

At a loss some triple is violated. Every alternative j must belong
to **every** violated triple and have $b_j=p_j(T)+1$ in each.
Otherwise shortening at j leaves a violation. This gives the bound.
It also gives an exact local test by including D12's condition on
the other row: after the initial shortening its capacity must be
at least $a_j-b_j+1$ for this alternative.

## All attainable patterns

Write i:T for a loss at i with exactly the three alternatives T.
Necessarily $i\notin T$. For each proposed support take the full
triangle's cross order h on T and construct

$$
 b_i=h+1,\qquad b_j=p_j(T)+1\ (j\in T),\qquad
 b_k=0\ (k\notin T\cup\{i\}),\qquad a_k=\max(0,b_k-h)
$$

where the last formula applies to every k. This single test suffices.

Indeed in any witness T is violated. Its full cross order must be
the order of every feasible rule on T: two different orders would
allow cancellation of the smaller by an integral affine combination,
giving a diagonal fit as in D11. Hence the displayed b is a lower
bound on the original lengths, with equality on T. Lowering to it
preserves row feasibility and each alternative diagonal fit. The
new a is diagonal-feasible because all its entries are at most 11
by the D10 and D11 tables, well below the pair limits. The resulting
request is feasible, loses at i, and each alternative survives.
Conversely a passing test is itself a witness.

| Failing row | No alternatives | One | Two | Three |
|---|---:|---:|---:|---:|
| 1 | 6 | 30 | 60 | 4 |
| 2 | 6 | 30 | 60 | 54 |

These count distinct (i, alternative set) patterns. The first row
allows only **1:234, 2:135, 4:135, 5:234** in the last column.
The second allows every pattern except **0:345, 1:345, 2:345,
3:012, 4:012, 5:012**. For example take failing row 1 with
$b=(0,85,83,84,0,85)$ and $a=(0,3,1,2,0,3)$. Lowering a at
2 gives repairs at 1,2,3,5. For smaller sets the replay constructs
witnesses by trying $p_j+1$ and $p_j+2$ on triples, raising $b_i$
to at least $h+1$ and taking the same minimal a. It checks all
possible repairs of every retained witness. The first three
counts exhaust the combinatorial upper bounds $6\binom5k$.

## Independent cuts by weighted interpolation

For a target row r with lengths l and input lengths $P_{ij}$ set
$d_j=\max(\mathbf1_{r=1,j=2},\max_i(l_i-P_{ij}))$ as in D12.
Anchor at a longest target row to remove the translation.
The remaining equations have coefficient rows
$C_i=(u^{d_1}\Delta X_{i1},u^{d_2}\Delta X_{i2})$ and targets
$y_i=\Delta Y_i$, modulo $u^{l_i}$. Omit lengths zero.

Add two rows (1,0) and (0,1), both with target and length zero.
Scale each entire equation by $u^{-l_i}$ over the Laurent series
field. The two added rows impose integrality of the solution
when each scaled error is required to lie in R.

1. Pick a scaled coefficient row containing an entry of least
   valuation. Among pairs containing it, choose the partner giving
   the determinant of least valuation.
2. Interpolate these two scaled equations exactly. Accept iff
   every remaining scaled residual has nonnegative valuation.

For the proof, permute columns so the chosen entry is first. Clear
the first column in every other row by an integral multiple of the
pivot. Each remaining two-row determinant is an integral linear
combination of determinants involving the pivot. Thus the chosen
pair minimizes valuation globally. It is nonsingular by the two
added rows. By Cramer's rule all scaled coefficient rows are integral
combinations of that pair. If a solution exists, exact interpolation
changes the two pivot predictions by integral errors, hence changes
all other predictions by integral errors. Conversely a passing
interpolant is integral by the two added rows, and anchoring restores
the translation.

Equivalently compare each scaled augmented three-row determinant
containing the pivots with their scaled two-row determinant. There
are at most five such checks, including integrality. With two added
pivots the zero solution suffices. With one added pivot only one
input column is used. With two real pivots there are at most three
remaining data checks and two integrality checks. This is a bound
on target tests after selecting pivots, not a minimality claim.

## Replay and scope

[Code](check.py) · [Results](expected.txt). From the repository root

```sh
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/witt-astra-18-dual13-fast
python3 research/chapter18/duality/matrix13/check.py /tmp/witt-astra-18-dual13-fast | diff -u research/chapter18/duality/matrix13/expected.txt -
```

The replay regenerates integer ghosts. It caches D12 minors to
compare greedy pivot selection with exhaustive pair selection and
the full minor test. It checks 240 seeded independent systems by
direct coefficient elimination too, plus 14 boundary systems against
the full minor test. The repair counts are for these six histories
in word coordinates. No new word windows or Lean theorems are claimed.
