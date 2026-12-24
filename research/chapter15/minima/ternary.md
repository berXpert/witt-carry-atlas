# When does replacing ternary probes help?

[Model and full-word costs](../erasure/README.md) · [Independent review](README.md) · [Reproduction](../../../CHECKS.md#ternary-search-and-period)

**There is a periodic advantage on a specified prefix.** The whole-word
question is harder. The two-digit and four-digit savings alone do not
give a rule by parity. We give the exact prefix result first, then the
consequences and limitations for the original probe model. This is a
research argument with a finite calculation. See the [cycle-three review](../boundsreview/review.md#finite-windows).

## The first three digits

Let $p=3$, $m=n-1\ge3$ and $D_i=3^n-3^i-2(n-i)$, with $D_n=0$.
Restrict the probes to $D_4<d\le D_1$. By [15.1](../README.md#151-reconstruction-at-infinity)
these 72 coefficients depend only on the first three digits. Every
three-digit prefix is allowed, with arbitrary tail. The goal here is
to recover those **three digits** after one known erasure. Define an
offset $s$ to mean the coefficient at $D_1-s$.

* Retaining offsets $0,4,20$ always costs exactly **five** readings.
  The two additions can both be chosen at offsets at most 25.
* Free choice costs **four** readings if
  $n\ne7$ and
  $n\bmod81\in\{3,6,7,15,25,42,52,57,60,61,79\}$.
  It costs **five** in every other case. The exceptional level $n=7$
  itself costs five. For example, both $n=6$ and $n=15$ save a reading.
  The pattern includes both parities, with 11 winning classes per 81 levels
  after the initial exception.

The [table](prefix_three.txt) lists one pair of backup offsets and the
first four-probe solution when one exists. Read it directly through
$n=202$. At larger levels take $41+((n-41)\bmod162)$ for the **witness**.
Only the cost indicator is asserted to repeat with period 81.

## Proof and finite certificate

Use the [reversed ghost equations](../erasure/bounds.md#reversed-ghosts)
with integral lifts. Write $F_j=z^{3^j-1}X_j(1/z)$ and
$E_j=z^{-2j}(F_j(w)-F_j(0))$ for zero-extended prefixes $w$. The zero
reference is the all-zero word at the same level. Subtracting a fixed
reference from every reading preserves every equality test.
The shift $2j$ converts the first 72 terms of $E_j$ into the desired
window. The minimum first-difference displacement is $2j$, including
at intermediate levels. All computations below retain exponents
$0,\ldots,71$ after the shift.

**Transition.** At $j\ge41$ the input ghost term has displacement
$3^j-1-2j\ge72$. An age $h$ starts at $\lambda_h=3^h-1-2h$.
Only ages 1, 2 and 3 can enter, at offsets 0, 4 and 20. Age four starts
at 72. The first nonlinear term has displacement at least
$\lambda_h+2(j-h)$, at least 80 for these ages. Thus, after cancellation
over the integers and reduction,
$$
 E_j=-F^2 E_{j-1}-z^4 F^8 E_{j-2}-z^{20}F^{26} E_{j-3}
 \pmod{3,z^{72}},
$$
where $F$ is the stable unshifted window at the zero reference.

**Stability.** The [verifier](prefix_three.py) checks $F_j$ for all 27
prefixes at $37\le j\le44$. To propagate equality, compare consecutive
ghost equations starting at 41. Only ages through three can enter the
unshifted window, since $3^4-1=80$. Agreement modulo 3 in a window implies
agreement of the $3^h$ powers modulo $3^{h+1}$ there by iterating the
binomial expansion. This cancels the $3^h$ denominator of each old term.
The input terms are out of range. For $1\le d\le72$ the direct term at
$d-1$ is, up to sign,
$\prod_{a=1}^{d-1}(1-3^j/a)/d$. In the consecutive difference each
changed factor contributes valuation at least $j-1-3$ and the final
division loses at most 3 more. This is positive throughout the induction.
The direct terms need only be compared by subtraction before reduction.

**Seeds and closure.** Direct [integral ghosts](../erasure/coefficients.py)
use reversal with exponent $3^j$, through degree $2\cdot44+72=160$
inclusive. The extra one in the array index accounts for that convention.
The computation advances from level 40, rechecks the four overlapping
levels 41 through 44, and verifies exact equality of the 27 normalized
rows at levels $(38,39,40)$ and $(200,201,202)$. This is the entire
ordered lag state, so the fixed transition repeats. Packing in the
transition uses radix $2^{16}$, strictly larger than $3\cdot72\cdot4$
for the three products of trit vectors.

**Minimum tests.** Counting gives a lower bound of four. At each
level 4 through 202 the three pivots are bijective. Precisely 81 unordered
pairs differ at just one pivot. The script checks every other coefficient
against those pairs, rules out any single backup, and finds a pair
covering them all. It checks every deletion of this five-set. A four-set
must give four bijective triples, hence each column must be balanced.
All balanced columns in the 72 positions enter the search. A four-set
is accepted exactly when all its triples are bijective, and exhaustion
certifies failure. The script asserts the residue rule on the complete
initial range and cycle. Since $81\mid162$, the rule continues thereafter.

## Consequences for whole words

For each later slot $i\ge4$ take the pivot $D_i$ and one offset from
the [ternary tail argument](../erasure/bounds.md#slots-after-the-prefix).
With $r=n-i$ the offset is 1 if $3\nmid r$, 3 if $3\mid r$ and $9\nmid r$,
and 4 if $9\mid r$. In brief, for a difference first occurring at $i$,
the constant-normalized reversal through degree four is
$F^{2r}-(r-1)z^4$ with $F=2+2z+2z^3+2z^4$ modulo $z^5$.
Indeed the direct and nonlinear terms start beyond four, and at most
one age-two step fits. Its $r-1$ possible positions give the correction.
The low five coefficients of $F$ are checked directly from level four,
then by stability. Later digits cannot alter them by 15.1. For the three
cases above the linear coefficient, its Frobenius translate or the
age-two correction respectively is nonzero. Every selected backup lies
strictly above $D_{i+1}$.

Pairs differing within the prefix are separated twice by its own probes.
When the prefixes agree, the first later disagreement has two witnesses
in its own interval. All degrees are distinct. This gives
$$
 q_D(3,m)\le 5+2(m-3)=2m-1,\qquad
 q_*(3,m)\le 4+2(m-3)=2m-2
$$
where the first bound holds for **every** $m\ge3$ and the second holds
on the winning levels above. The small cases $m=1,2$ retain the previous
bounds. The earlier $2m$ construction is preserved for replay.

For $m=5$ the offsets $0,4,24,33$ and two probes for each remaining
slot give degrees $716,712,692,683,644,643,484,483$. This costs eight,
also achievable while keeping all five original pivots. The prefix
saving therefore improves a particular construction. It does not
separate the two unrestricted whole-word optima at this length.
At $m=4$, the [six-probe example](README.md#two-exact-minima) saves a
reading even though $n=5$ has no three-digit prefix saving. Cross-interval
comparisons matter. A strict whole-word advantage for infinitely many
lengths remains open.
