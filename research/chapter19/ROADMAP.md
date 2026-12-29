# Chapter 19 roadmap

## RR2 · Closed

[Nine-unit synthesis](rr2/README.md) from `dbd66211` · [Forecast](rr2/forecast.md)
`3d0d5c2` · [Ghost census](rr2/ghost/README.md) `dcf61042` ·
[Degree review](rr2/degree/README.md) `a6c67211` ·
[Lean](rr2/formal/README.md) `12a9926a` · [Dual recurrence](rr2/moments.py)
`714add3` · [Replay](../../CHECKS.md#chapter-19-rr2)

All 512 words were checked. Two pairs determine depth at equal signs
and three are necessary at opposite signs. Two disjoint affine planes
span the cubic obstruction at opposite signs after three or four pairs.
A recurrence using affine pullbacks matches the supported dual spaces
at every cut. The original assignments are preserved below.

## RR3 · Proposed next test

At eleven units, do affine plane sums still span the cubic obstruction
on the full image? Start from freshly fetched integrated main. Freeze
the prediction before enumerating all 2,048 unit words. At each sign
pair keep the five prefix images separate and flag conflicts first.

1. Compare integer ghosts with sparse slots at M = 243. Compute raw H
   below 3888 with parents through 1457. Keep censoring explicit.
2. Propagate moments until two successive ranks agree. Do not assume
   degree five suffices. Compare ranks with direct evaluation, and
   record minimum indicator degrees only where they descend.
3. Generate affine planes contained in the images. Compare the rank of
   their indicator span with the cubic defect. If it falls short, give
   a weight outside that span and a function passing every plane test
   that cannot be cubic. Otherwise give an independent plane basis.
4. Select a minimal explicit conflict or lower certificate for formal
   verification. Keep this proposal separate from the RR2 results.


## RR1 · Closed

[Paper I](README.md) starts at Chapter 18 merge `86d1791f`.
[Forecast](forecast.md) `4a3e7671` · [Independent review](review/README.md)
`cd314237` · [Reproduction](../../CHECKS.md#chapter-19).

The word complex separates repeated histories from degree constraints.
Duality tests the latter by polynomials supported on the reachable
image. The five-unit plane admits a direct product description. At
seven units the extra pair after contact is known still changes the
rank profile. It supplies a degree-two function as a coordinate.
The direct contact formulas have sharp degree two at both longer cuts.

## RR2 · Original assignment

Does the second pair still supply every contact indicator as a quadratic
at nine units? Start from freshly fetched integrated main. Freeze the
prediction before running the 512 unit words. Keep all four sign sectors,
the full formal domain for membership and only reachable points for
contact interpolation. Preserve conflicts before computing degrees.

1. Compare the sparse slots with integer ghosts. At M = 81 use raw H
   below 1296, parents through 485 and all four pair prefixes. Report
   saturation at the cutoff separately. Under the Paper III transfer,
   h below 1296 gives excess h − 486 at denominator 30618.
2. At each prefix, record the first conflicting histories or a formula
   for each depth indicator with a matching lower bound by a weighted
   sum. Compare the minimum degree for the additional slot whenever
   a projection is bijective.
3. Seek a recurrence predicting the supported dual space from the pair
   update without enumerating all words. Compare its output with direct
   ranks before proposing a family theorem. A counterexample to the
   quadratic guess should include the first failing signs and prefix.

The finite duality proof is general. Predicting the arithmetic image
and filtered ranks from the carry law remains open. No later paper
depends on a presumed positive answer.
