# Ternary terminal exponents

Astra Lean · Base `56840a0d11f89fe912ec392505dcf83515701afa`.
[Previous reduction](../formal/README.md) · [Lean sources](../../../lean/WittCarryAtlas/Nonlinear/)

**Partial formalization.** All results use actual Witt responses over
the ternary field. An exponent vector a indexes a digit monomial.
Its final exponent is distinct from the final input digit x summed
over during interpolation. Write R(a) for the raw interpolation sum
and G(a) for correctness of the scheduled leading term of the Chapter 16
transform. The raw sum uses the interpolation weights even for unit
vectors, where Chapter 16 uses a two-word difference.

## Exponent two

The weight for exponent two is −1 for each of the three possible digits.
Summing the three children gives the parent, hence

$$
R(a2)=-R(a),\qquad \operatorname{top}(a2)=\operatorname{top}(a).
$$

For a unit vector, R(a) is the response at the negative unit word minus
that at the positive unit word. Chapter 15 gives its degree independently
of the modified transform. Thus `good_extend_two` proves G(a) implies
G(a2) without exceptions. Repetition handles every trailing run of twos.

## Exponent one

Let q(a,w) denote the raw interpolation weight. The weights for the
new digit are 0, −1, 1 in input order 0, 1, 2. The two signed children
differ by twice the squared response. In characteristic three this gives

$$
R(a1)=-\sum_w q(a,w)U(w)^2,\qquad
\operatorname{top}(a1)=\operatorname{top}(a)+3^{|a|+1}-1.
$$

For a unit prefix this is a difference of squares up to sign. Its two
factors are the difference and sum of the signed unit responses. Chapter
15 gives the degree of the difference. The sum retains full degree since
both leading coefficients are −1. The theorem `unit_one_good` therefore
proves G(a1) unconditionally for every unit prefix a, including arbitrary
spacing of the two unit exponents.

## Remaining work

`ternary_of_nonlinear_prefix` proves length-N independence assuming
G(a0) and G(a1) for every prefix a of length m less than N that is
neither zero nor a unit vector. No terminal-two case remains. At length
two the hypotheses in this reduction concern only 20 and 21. Universal
independence is still conditional here.

## Replay

The modules compiled with Lean 4.30.0 and the project's pinned Mathlib.
The seven axiom checks reported only `propext`, `Classical.choice` and
`Quot.sound`.

```sh
cd lean
lake build WittCarryAtlas.Nonlinear.Squares
lake env lean --stdin <<'LEAN'
import WittCarryAtlas.Nonlinear.Squares
open WittCarryAtlas.Independence
#print axioms strip_two
#print axioms raw_unit_top
#print axioms good_extend_two
#print axioms ternary_of_zero_one
#print axioms strip_one
#print axioms unit_one_good
#print axioms ternary_of_nonlinear_prefix
LEAN
```
