# Cycle 23 · the first degree where parent differences disagree

Base `b85259a319712dd2c74fefabb4c9c45bf1ab2a34` on
`codex/lean-18-lift23`. [Lift23.lean](../../../lean/WittCarryAtlas/Binomial/Lift23.lean)
compares the [fixed-width formal map](../formal22/README.md) and the
[linked difference law](../lifts22/README.md). All degrees in this note
are inclusive. The Lean predicates use exclusive cutoffs.

## The polynomial statement

Let s,u be nonzero in F₃. Write D for the parent difference and Q for the
difference between the two appended parents. Assume Q agrees with −D³
through 1224. The formal map is exactly F = −u X^810 D, the specialization
of Lift22.mapA at multiplier u and signs s,−s. If D starts at j with
coefficient c and 405 < j ≤ 414, then `mismatch` proves

    first degree of F−Q = 810+j,     coefficient = −u c.

Indeed 810+j < 3j. The first actual term is −c at 3j if 3j ≤ 1224.
For j ≥ 409 the actual jet is zero (`actual_first`, `actual_silent`).
In particular j = 408 gives 1218 versus 1224. The strict inequality is
essential. With u = 1 and D = X^405 the two polynomials coincide
(`boundary`). For any D zero through 405, equality through 1224 is
equivalent to D being zero through 414 (`agreement`).

At ord g = 486, m = 729+r and 0 ≤ r ≤ 30, `survives` says a first term
at j admits a formal kernel partner h exactly when 1215+r ≤ 3j.
Thus degree 408 is lost at r = 10, and 414 at r = 28. Theorem
`last_slot` shows a nonzero formal parent jet in the kernel exists
exactly for r ≤ 27. These are statements about the linear kernel.

## What the word calculation proves

For each source W take any number of initial zeros followed by eleven
units. Split the units as five, two pairs, and the last two digits a,b.
Let Y = A(W without b), E = sB(W) − A(W)², and P = A(W followed by −s).
This P is the parent before the last digit of the pair (−s,−s).
Theorems `word_step` and `eleven` prove through degree 1295 that

    P = −Y³ − sE.

The sign update gives P = −B(W) − sE exactly. The Start.v formula at
m = 27 and the lower bound 324 for Y remove the fourth power up to
degree 1295. This derivation only requires s nonzero.

For two histories use the same s and the same nonzero formal multiplier
u. Fix the entire E observation through 1244, **including cube slots**.
Theorem `linked` needs agreement only through 1224. Subtracting cancels
the E terms, giving Q = −D³ through 1224. For a first difference in
408–414, `raw` gives the first mismatch. Theorem `transformed` permits a
different order-one polynomial substitution for each history. Apply it
to Y, E and P together before testing the hypotheses.

The eight-key application additionally identifies u with the common
leading g coefficient, assumes the specified tie pair and fixes the
earlier parent and g observations. The comparison needs only the common
s,u, discrepancy agreement and the stated first degree. It does not
establish which degrees occur in those fibers, count their histories,
or test membership after pooling unrelated targets.

## Replay from the repository root

```sh
cd lean
lake build WittCarryAtlas.Binomial.Lift23
lake env lean ../research/chapter18/formal23/Audit.lean
```

The targeted build passed. The 17 audited declarations depend only on
propext, Classical.choice and Quot.sound.
