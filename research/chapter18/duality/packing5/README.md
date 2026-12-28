# D5 · Polynomial interpretation of the D4 packing certificates

Base `b760d5453bd9503b6c3511f47042190de7446653` on
`codex/lean-18-dual5-pack`. [Packing5.lean](Packing5.lean) imports
[the literal D4 certificates](../witness4/Witness.lean) unchanged.
No new word search or census.

## What Lean proves

The four theorems ending in `Polynomial` transfer all thirteen packed
differences and residuals to actual polynomial coefficients over
$K=\mathbf F_3$. After deleting terms of degrees divisible by m from
a sparse list p, write $P$ for the resulting polynomial. Write $Q$
similarly for q. If U has the parameter coefficients in ascending
order, `diff` reads $P(XU(X))+2Q(X)$ and `res` reads
$H(X)+cX^k E(X)$ with the same input projection. Each result lists
the nonzero terms of degree prime to three when $m=3$, or more
generally of degree **not divisible by m**, in the indicated
absolute half-open window. In the mod-27 test only the first term
is asserted.

* `fiveOrbitPolynomial` checks the four H tests on [126,144).
  The original parameter leaves a single mod-9 defect at 141.
  The corrected parameter removes it and leaves a mod-27 head at 126.
* `fiveJointPolynomial` checks the E tests on [46,54), the H defect
  on [126,144), and both shifted differences on [136,144).
* `sevenOrbitPolynomial` checks that the same parameter of linear
  coefficient two aligns both projections on [142,162) and [412,432).
* `sevenDifferencePolynomial` checks raw H heads and opposite
  residual coefficients at 431 on [412,432).

## Why packing is valid

`digit` proves by division by X that evaluating a polynomial over
the naturals at B recovers its coefficients as digits if its value
at one is below B. `evalRow` computes both evaluations.
`combine` uses the **actual** combined mass, checked separately
by the kernel for every literal test. This avoids a worst-case
bound on coefficient growth.

`cube` and `correctPower` prove the Frobenius shortcut modulo
$X^{20}$, including replacement of the 27th power by the constant.
`correctRow` sums the errors. `decode` reads all digits in a
window of length at most 20. `shift` restores the common monomial
factor. The two interpretation lemmas use explicit support checks
on both projected inputs to justify the offsets.

These statements start with the literal lists and explicitly project
before substitution. They do not derive the jets from words, prove
orbit classification or establish contact. For the separate Python
ghost check use [D4's replay](../witness4/README.md). The conclusions
about the two examples are in [D3](../orbit3/README.md).

## Replay and audit

With Lean 4.30.0 and the project's built Mathlib packages, run
`bash replay.sh` here, optionally passing the absolute directory
of a compatible `lean/.lake` cache. This builds D4 in scratch space
and checks D5. The six D4 declarations report no axioms. All fourteen
D5 reports list only `propext`, `Classical.choice` and `Quot.sound`.
