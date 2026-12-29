# RR21 · Independent test by projection and direct evaluation

Base `04b68cb1bff8db31a2722dd879b0a0328184b9a5`.
[Program](check.py) · [Recorded output](expected.txt)

The checker was fixed at `bd03d8b` before receiving the
[frozen forecast](../forecast.txt) `19c01d3`. The first projection
after that freeze gave 8,780 distinct sites out of 244,944 trials.
Four sites each carry both observed leading trits at depth 32832
and one trit at 32856. Neither depth nor the leading trit descends
to this shorter image. All predicted dimensions through degree six
agree, with compatibility costs 1, 4, 4, 1, 0, 0, 0.

## What is independent

We use the complete [RR8 observation table](../../rr8/image/README.md)
as input. This check shares the baseline history and substitution
census. It does not use the predicted ideal generators, a description
of the projected strata by equations, or any rank tables. It computes
the three ranks separately on **all** distinct sites at the new cut.

## Projection and multiplicities

Retain the fourteen offsets from −2187 through 24 in each series
(absolute cuts 6585 and 10959), deleting the two entries at offset 27.
Sum the multiplicities of all preimages of each projected observation.
The eighth elementary parameter acts trivially here. On a positive
offset j the earliest possible shift is 24 and j is at least three.
At offset zero the stride is at least 2187. At a negative offset
−a the stride is at least a and $7a>24$. Therefore each shorter
parameter jet corresponds to exactly three longer ones. Division by
three applies to the aggregated multiplicity, even if a single RR8
row has weight indivisible by three.

Fiber loss means the dimension lost on passing from functions of
history and truncated substitution to functions of the measured site.
We also record the drop in distinct sites from RR8 separately, and
check descent for depth and the observed leading trit by retaining all
labels over every projected site.

## Rank calculation

Represent ternary rows by two bit sets for +1 and −1. Use highest
occupied bit as pivot, normalizing the nonzero entry to +1.
At degree one insert the constant and the 28 coordinate rows.
For each subsequent degree multiply every new basis row of the last
degree pointwise by every nonconstant degree-one basis row and insert
the resulting vectors by elimination.

Indeed write $C_d=C_{d-1}+E_d$ with $E_d$ spanned by rows added
at degree d. Then $C_{d+1}=C_1C_d=C_d+E_1E_d$, taking spans of
products. Thus elimination may replace each generating row by its
remainder at the step of insertion. The calculation compares ranks
through degree six, with no extrapolation built into the program.

## Additional test of the predicted basis

After recording the direct ranks, [a separate test](basis.py)
reads the frozen forecast. For each candidate monomial m of degree d
it tries to append the vector $(0,m|_R)$ to the pooled degree-d
evaluation space, retaining previously appended vectors at that
degree. All insertions succeed. The augmented rank equals the sum
of the direct local ranks. This verifies that the candidates span
the exact compatibility quotient and are independent there. The
homogenizing variable Z evaluates to one.

Replay from repository root with Python 3.10 or later.

```sh
set -eo pipefail
r=research/chapter19/rr21/review
python3 -B "$r/check.py" | diff -u "$r/expected.txt" -
python3 -B "$r/basis.py" "$r/../forecast.txt"
```
