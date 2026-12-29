# RR23 · Independent census and rank audit

Base `7cf8c712253acf3ecacb0788761f920e387ae3fd`. The [checker](check.py)
was prepared at `be1a0b4` and the normalized lift report at `ab4c678`.
The first transformed census ran after the [forecast](../forecast.txt)
freeze `45760ce`. The subsequent group breakdown, sibling multiplicity
checks and optional residual export reproduce the first ranks and counts.

## Regeneration

Use the same 56 RR5 histories and integer ghost executable. Recompute
the raw jets through absolute indices 6597 and 10971. Check that all
nonzero terms lie at offsets −2187, −729, −243, −81, −27 and 0 through
36 in steps of three. For each orientation e, carry the observed head
label $(h,e^h L)$ along with the jet. Apply elementary substitutions
$t\mapsto t(1+ct^k)$ for all three c at each $k=1,\ldots,11$.
The coefficient from exponent n sent to $n+rk$ is multiplied by
$\binom nr c^r$, with exact binomial coefficients before reduction.
Aggregate equal labeled states after each step and check the total.

Each step fixes the next coefficient of $f/(et)$ uniquely. For $k\ge12$
positive offsets have minimum nontrivial shift 36, zero has stride at
least 2187 and the negative offset $-a$ moves no earlier than $(k-1)a$.
Thus later factors cannot change the outcome. The analogous bounds
at the shorter cuts allow dropping each last pair and dividing each
pooled multiplicity by three. All projections have equal multiplicity
among children of a fixed parent. Continuing to 27 recovers every
[RR8](../../rr8/image/README.md) labeled multiplicity.

## New lifts

At 33 all 78,732 grid parents have lifts $(-a,a)$ for each ternary a
and all 132 residual parents append zero. At 36 record both the raw pair
and $(U_{36}+V_{36}+V_{12},V_{36})$. The normalized pair takes exactly
the values $(0,a)$ for every grid parent. Residual raw lifts split as follows.

| Parents at 33 | Number | Raw pairs at 36 |
|---|---:|---|
| Opposite signs at 32805 | 36 | $(-a,a)$ |
| Equal signs at 32814 | 36 | $(0,a)$ |
| All other residual parents | 60 | $(0,0)$ |

Thus 19,840,464 trials give 708,864 observations at 36 and 6,613,488
trials give 236,328 observations at 33. Both cuts retain unique targets.

## Direct evaluation through degree four

For m entries per series, take the two signs x and $U_0-V_6$ shifted
to 0 and 1, followed by $V_6,V_9,\ldots$ through the cut. Determine
an affine map from the zero and axis keys. Check reconstruction of
every coordinate on every grid site. This proves injectivity of the
key map, and the range and observed cardinality certify the full box.

Keep keys of coordinate sum at most four. The Newton products indexed
by those keys have the reduced leading monomials through degree four.
Each product vanishes on earlier keys in increasing sum order and is
nonzero at its own key. Hence the selected nodes detect all grid
readings through degree four. Compute ranks by [ternary bit-pair
elimination](../../rr21/review/check.py) separately on the selected
grid nodes, all residual sites, and their union. The [observed](expected.txt)
compatibility costs from the three ranks are 1, 5, 9, 8, 4 at 33
and 1, 6, 13, 16, 14 at 36. Neither the census nor the rank calculation
reads predicted coefficients or the proposed chart descriptions.

Run from the repository root with the compiled ghost executable.
An optional second argument names an existing scratch directory for
the sorted residual trit strings in `33.txt` and `36.txt`.

```sh
set -eo pipefail
r=research/chapter19/rr23/review
python3 -B "$r/check.py" "$ghost" | diff -u "$r/expected.txt" -
```
