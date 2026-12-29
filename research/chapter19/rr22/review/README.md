# RR22 · Independent regeneration and interpolation audit

Base `fee8567e9bb9b2456d43b4a3afbaf7ae5a05314f`. The
[checker](check.py) was prepared at `2290f63` and extended to record
all lift shapes at `1ad6c7d`. The first census ran after prediction
freeze `6647092`. The [output](expected.txt) was reproduced after
switching from separate binomial calls to the exact integer recurrence.
No prediction or chart equations enter the generation of the image.

## Generate and project

Read the 56 RR5 silent histories and their head labels. Recompute both
raw series using the common integer ghost binary through 10965, retaining
coefficients through 6591 and 10965 respectively. Check every omitted
coefficient within these cuts vanishes. Begin with either orientation e
and transform the head trit by $e^h$. Apply the elementary changes
$t\mapsto t(1+ct^k)$ in order $k=1,\ldots,9$, with three choices each.
For absolute degree n send the original coefficient to degree $n+kr$
with multiplier $\binom nr c^r$ for every r in range. Check that each
nonzero term lands on a retained offset. Pool identical labeled jets
after every step, adding multiplicities.

Each k gives a unique choice of the next coefficient of $f/(et)$,
leaving earlier coefficients unchanged. No later factors can affect
the jets. At positive offsets a nonzero shift for $k\ge10$ is at
least 30 by Frobenius. At zero the stride is at least 2187. At a
negative offset $-a$ the stride is at least a, so the shifted offset
is at least $9a>30$. Thus the 2,204,496 counted trials exhaust the
history and parameter choices at this truncation.

Projection drops the last entry of each series. At every projected
key and head label compare the aggregated count with three times its
[RR8 multiplicity](../../rr8/image/README.md). The ninth elementary
change acts trivially at cut 27. All 26,376 comparisons pass.
Each grid parent has exactly the three children with offset pair
$(0,0),(1,2),(2,1)$ and four preimages each. All 132 other parents
have just the zero pair. No observation has conflicting targets.

## Direct ranks

For each grid point take the key $(x-1,\Delta-1,V_6,\ldots,V_{30})$
with offsets in steps of three, $x=U_{-2187}$ and $\Delta=U_0-V_6$
reduced to 1 or 2 before subtracting one. Verify bijectivity onto
the full two-binary, nine-ternary box by range and cardinality.
Fit all 32 coordinates affinely from the zero and axis keys, then
test the reconstruction on **every** grid point.

For degrees through six keep all box keys of coordinate sum at most
six. This is an exact evaluation set. After reducing powers in each
coordinate the Newton products indexed by these keys form a basis,
since their leading monomials cover the reduced monomials through
degree six. The factor of index j in one coordinate is the product
of the differences from 0 through j−1. Evaluation is triangular
in increasing key sum with nonzero diagonal. Consequently a polynomial
vanishing on the sample vanishes over the entire grid.

Use [direct ternary elimination](../../rr21/review/check.py) separately
on these 6,700 sites, on all 132 residual sites, and on their union.
Grid ranks also match the counts of keys through each degree. The
observed defects from subtracting joint rank from the sum of local
ranks are 1, 5, 9, 8, 4, 1, 0. At degree six all residual readings
extend by zero on the grid, and they continue to do so at higher
degrees by inclusion.

## Replay

Run from the repository root with the compiled ghost binary.

```sh
set -eo pipefail
r=research/chapter19/rr22/review
python3 -B "$r/check.py" "$ghost" | diff -u "$r/expected.txt" -
```
