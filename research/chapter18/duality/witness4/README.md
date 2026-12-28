# D4 · Finite certificates for the two D3 orbit witnesses

Base `b14612eed364c772da6818fade787834ab8d18c2` on
`codex/vela-18-dual4-witness`. This reuses the four histories in
[D3 §§2–3](../orbit3/README.md). No new census or search.

[Witness.lean](Witness.lean) checks six closed arithmetic propositions
with Lean 4.30.0 and Std using `decide +kernel`. All six print no
axioms. The input premise is that the eight sparse lists in the source
are the complete **raw** ternary jets of the indicated histories,
in increasing order with absent coefficients zero. For each row,
e,h are E,H of the first history and u,v those of the second.

| Suffix | Histories | E,H exclusive cuts | Raw H depths |
|---|---|---|---|
| 5 | 12112, 12212 | 54, 144 | 126, 132 |
| 7 | 1221121, 1221122 | 162, 432 | 396, 378 |

The Lean propositions concern those literal lists. [inputs.py](inputs.py)
independently of Lean regenerates them using D3's existing Python
ghost replays, including their assertions. The word equations, the
passage to contact and the general substitution and invariance arguments
remain outside these certificates.

## Results

* `fiveHeads` checks raw depths and both leading terms at each of the
  first three quotient levels. `fiveOrbit` verifies the original
  alignment modulo cubes, the sole defect $2t^{141}$ modulo ninth
  powers, its disappearance after adding $2t^6$ to the parameter,
  and the remaining degree-126 difference modulo 27th powers.
* `fiveJoint` checks both full defect lists for the two sharp-cut
  witnesses. The modified parameter aligns H modulo ninth powers and
  misses projected E first at 50. The other parameter aligns projected
  E and misses projected H first at 140. The two projected residuals
  $H-t^{90}E$ start at 140 and 142. The obstruction to simultaneous
  alignment at cuts 51,141 uses the D3 residual argument.
* `sevenOrbit` checks that the **same** parameter of sign − aligns
  both projections through 161 and 431. `sevenDifference` checks
  unequal raw depths and opposite projected $H+t^{270}E$ at 431.
  Ruling out a tangent alignment uses the transformation law in D3.

## Reading the arithmetic

Lists f, f', g and neg give $U=f(t)/t$ in increasing degree.
`proj m` omits multiples of m. Those monomials remain multiples
of m under substitution for $m=3,9,27$ by Frobenius.
`defect` takes transformed first minus second, reducing again
after substitution. `residual` packs E with its origin lowered by
the shift so that equal digit positions add at the desired H degrees.

Here is the justification for the packing algorithm, separate from
the Lean equalities. After removing the monomial $t^i$, at most
20 coefficients of $U^i$ matter. Write $i=a+3b+9c+27d$, with a,b,c
ternary digits. In this window Frobenius gives
$U(t)^a U(t^3)^b U(t^9)^c U(0)^d$. Evaluate that product at
$B=2^{64}$ over the natural numbers. The sum of its coefficients is
at most $40^6 2^{15}$ since $i<432$. After shifting by the degree
relative to the packing origin, summing at most 20 terms of weight
at most two per jet, and combining two jets with weights one and
at most two, every integer coefficient is below B. Thus extracting
base-B digits and reducing modulo three computes exactly the desired
trits. `bounds` checks the numerical inequality, the unit bounds
and the relevant support conditions. The general polynomial argument
is on paper.

## Reproduction

From this directory with Python 3 and the Lean toolchain installed,
run `bash replay.sh`. To check just the certificates and their axiom
reports run `lean +v4.30.0 Witness.lean`. Neither requires a project
build or Mathlib.
