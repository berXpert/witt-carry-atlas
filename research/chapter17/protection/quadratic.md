# A quadratic schedule without exceptions

The [first nonlinear construction](README.md) kept the sum of all four
inputs and needed three table entries to correct its last check. Can
three quadratic polynomials do the same job?

Yes, if we allow the first check to change. Use degrees 972, 984, 988,
990 for a,b,c,d. Put $t=c^2+d^2$ in the ternary field. Use the first
$r$ outputs below for $r$ known erasures, up to three.

$$
h_1=a-b+d+t,\qquad
h_2=a+d+ad+b^2-bd+t,\qquad
h_3=a+b+d+ad+bd+t.
$$

The three formulas have 5, 7 and 7 nonzero monomials after expansion.
They depend on all four readings and meet the lower bound of one added
symbol per loss. In contrast, keeping $a+b+c+d$ as one output prevents
**every** three-check solution of total degree at most two on these
four variables. This obstruction concerns that fixed sum. It does not
exclude a higher-degree solution or the original lookup table.

## Finite optimality certificate

Run [quadratic.py](quadratic.py) with NumPy and assertions enabled.
The [78 pairs](../twelve/witnesses.tsv) exhaust all relevant pairs by
the full census. The [80 endpoint projections](projection.tsv) retain
the actual values needed for nonlinear comparisons.

1. Drop constants and identify a polynomial with its negative. Neither
   operation affects the distances. Enumerate all $3^{14}$ coefficient
   vectors for four linear and ten quadratic monomials, including squares.
   Each of three checks must hit every distance-one pair. Exactly 4,320
   candidates survive after normalization.
2. A distance-two pair must be hit at least twice. Equivalently each
   pair of checks must cover all distance-two witnesses. There are
   664,848 compatible unordered pairs, allowing repetition.
3. Sort by number of terms. For each compatible pair intersect its
   two sets of compatible partners. Retain only partners hitting every
   distance-three witness missed by the first two checks. Enforce
   nondecreasing index, including equality. The first surviving partner
   minimizes terms for that pair. Check the entire surviving set for
   the fixed sum, including as a possible third partner.

The minimum is 19 expanded nonconstant terms, counting repetitions
between outputs separately. This measures the written polynomials.
Shared computations such as t can reduce the actual operation count.
All conclusions here are finite and conditional on the specified
window, four inputs and three output symbols.
