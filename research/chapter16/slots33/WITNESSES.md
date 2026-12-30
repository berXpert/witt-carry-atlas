# Additional propagation test

This diagnostic leaves the [primary projection](FREEZE.md) unchanged.
Specify it before examining the twelve- and thirteen-digit ranks.

Interpolate the suffix of PU over the ternary field. With j prefix
trits select every exponent string consisting of j−1 arbitrary trits
followed by one square for odd n or two squares for even n. There
are 3^(j−1) columns. Test independence on the full set of opposite
rows, and repeat separately for PV. At fixed parity every selected
string has three children by inserting a trit immediately before
the terminal squares. The all-square string stays in this family.

Test the stricter rule of using only rows x whose first trit is 1.
These rows also triple at each two-step extension, by appending a
prefix trit. Report all losses, including any repairs needed using
the other opposite rows. Perform these tests at all lengths 3–13.
They are finite tests of propagating a family of witnesses, with no
assumption that independence at one length implies it at the next.

## Nested row search

After the diagnostic through eleven, before measuring the new ranks,
retain every nine-element subset of the 13 length-three opposite
representatives giving invertible minors at all lengths 7 through 11.
At prefix length j use every extension of a selected representative by
j−3 trits, in lexicographic order. The columns are unchanged from above.
Test each surviving seed without repair at 12, then 13.

Of 715 possible seeds, 58 work through eleven on U and 43 on V.
Four work for both. They are listed here as zero-based indices among
the thirteen representatives.

~~~
0 1 3 4 5 6 8 9 11
0 1 3 5 6 7 8 9 11
0 3 4 6 7 8 10 11 12
2 3 4 5 6 8 9 10 12
~~~

A common seed would propagate both families of odd tests on both
parities in the measured range. Individual successes are separate
claims. This search is an extra diagnostic and no seed is used to
adjust the primary projection.

## One mixed row

After the failure of all four common seeds at twelve and before the
thirteen-digit ranks, try a secondary search. Keep eight of the
thirteen coordinates and add one row $e_a\pm e_b$ on two unused
coordinates $a<b$. Extend each of these nine tests by all tails,
using **the same tail** on both summands. Test all
$\binom{13}8\binom52\cdot2=25740$ choices against both slots at
every length from seven through thirteen. This is a repair experiment
on the same projected matrices. It leaves all previous tests in place.

## Joint minors

An additional diagnostic after seeing twelve and before seeing
thirteen. Test **the stack** on the same 715 coordinate seeds with
the same descendants, keeping all the prescribed suffix columns and
also their copies with the **final** square replaced by a linear
exponent. This doubles the number of columns and gives a square
minor on both blocks together. Require its determinant to be nonzero
throughout 7–13. Report whether a seed of this kind can even be the
nine projective points outside a single projective line over the
ternary field. This test needs neither of the two individual
determinants on the smaller column set.
