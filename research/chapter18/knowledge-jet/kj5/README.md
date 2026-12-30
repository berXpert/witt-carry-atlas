# KJ5 · Minimum projected E prefix with a separate quotient

Vela · base `2a3fb9d85b97a0305ad905b4466570ab861bfaf9` ·
[Population](population/README.md) · [Direct witnesses](review/README.md) ·
[Lookup](decoder/README.md) · [Lean](../../formal-kj5/README.md)

**Four E positions suffice and are necessary if the quotient can
reach 123 terms. At 120 quotient terms the minimum is six.**
These lengths include the supplied head and slots erased by projection.
For the [KJ4](../kj4/README.md) tangent action, the two optimal
uniform pairs are **(6, 120)** and **(4, 123)** in E, quotient order.

| Nominal quotient length | Least E length | Worst-case additional E trits |
|---|---:|---:|
| Through 119 | Impossible even with full E | — |
| 120–122 | 6 | 3 |
| 123–324 | 4 | 2 |

## Measurement and cost

Use the 245760 Cycle 39 parents, supplied x,s and projected E
head $(648+k,c)$. As before, a zero projected prefix below 845
pools the higher heads by signs and needs no quotient. Predict
the depth and H trit of both children $(-s,j)$ for j=1,2.
Apply one common parameter with linear coefficient one over F3.

Count E positions from degree $648+k$ and quotient terms from
degree 324 of $E'/A'=t^{324}T$. The E projection erases degrees
divisible by three. Keep the whole quotient ordinary, including
its cube degrees. Under $t\mapsto tU$ the stripped quotient
becomes $U^{324}T(tU)$. Both nominal lengths are clipped at
$C-k$ for raw cut C=311 or 324. A supplied head by itself is
length one. Supplying no further E positions does not suffice.

[KJ4](../kj4/population/README.md) still requires acquisition of
both E and A to common relative cut 311 when H is omitted. At that
cut k=188 has 123 quotient terms available, k=191 only 120.
The shorter E prefix concerns what remains after division.
The six-position window has two erased slots and a supplied head.
The four-position window has one erased slot and a supplied head.

A separate consequence is a **sharp absolute endpoint of degree 842**
for auxiliary E with the head still supplied, at every nominal
quotient length at least 120. The [head-specific table](population/README.md)
only needs extra trits through stripped indices 193, 193 and 194
at k=188,190,191 respectively. The full-quotient k=191 obstruction
below agrees at every projected degree below $648+191+3=842$.

## Why the two minima are sharp

The [sweep](population/prefix.txt) checks the two sufficient pairs
and the changes in the required prefix by head. At 120 quotient
terms, 192006 parents need no E beyond the supplied head or pooled
case. At full cut 311 that count rises to 211206.

[Direct ghost replay](review/expected.txt) gives three failures
that complete the classification by monotonicity.

* At k=191, `011111012212` and `011122012211` match full projected E
  and 119 quotient terms. Under another tangent map they match three
  E positions and the full 133-term quotient at raw cut 324.
* At k=188, `12111012212` and `12111012211` match five E positions and
  122 quotient terms.

These pairs have different child depths, so the frontier also holds
for depth prediction alone. At either optimum the [decoder](decoder/README.md)
normalizes the pair and uses a fixed set of 11 or 13 quotient coordinates
respectively. These minima apply to that particular coordinate model.

[Lean](../../formal-kj5/README.md) verifies the tangent coefficient
update, extension for E alone and the classification conditional on
monotonicity and the five finite upper and lower facts. The parent
reduction, searches and ghost comparisons remain computational.

[Replay](../../../../CHECKS.md#kj5-projected-e-prefix) ·
[Roadmap](../../ROADMAP.md#kj5--projected-e-prefix)
