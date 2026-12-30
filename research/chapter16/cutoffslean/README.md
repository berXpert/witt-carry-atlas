# Which ties have enough ghost precision?

Astra Lean · Chapter 16 cycle 27 · Base `456295d1c7ca135166308ba400f5cccdb7696c4f`

Let $w$ be a ternary Witt word with first order $m=d(w)$ and second
order $e(w)=2m$. The [cutoff theorems](../../../lean/WittCarryAtlas/High16/Cutoffs.lean)
prove for **every safe tie**

$$
 2W_0(w)\ge9m,\qquad W_1(w)\ge9m,\qquad 2W_2(w)\ge27m.
$$

Here $W_j$ is the exclusive cutoff `Transport.win w j`.
In particular `tie_of_safe` discharges both numerical assumptions of the
[cycle 26 word theorems](../windowslean/README.md). Safety excludes
each completed edge $p0$ where $p$ ends in a unit, $d(p)=e(p)$ and
$2d(p0)\ge3d(p)$. The word may stop at such a $p$.

## A more local hypothesis

For a unit-ending tie, `clear_cutoffs` and `tie_of_clear` require only
that no prefix $pb$ has all four properties

* $p$ does not end in a unit.
* $b$ is a unit.
* $d(pb)>2d(p)$.
* $e(pb)=4d(p)$.

This is the predicate `clear`. Safety implies it because cancellation
requires $e(p)=2d(p)$, whereas safety gives
$e(p)>2d(p)$ at each non-unit ending.
There is no assumption here about exceptional edges elsewhere in the tree.

The [state induction](../../../lean/WittCarryAtlas/High16/CutoffScales.lean)
attaches scales $P,Q$ to a unit ending and to each of the three zero
states C, E and O. The unit scales are $\min(3d,2e)$ and $\min(2d,e)$.
The key transition inequalities are $P'\le3Q$ and $Q'\le P$.
Simply reusing the safe growth proof after an arbitrary zero rise
would leave the O boundary $2d=3h$ unresolved. There the second
order at the signed child is exactly $4d$, but cancellation can break
the first scale bound. This is the only step using the local exclusion.
The induction keeps $W_3\ge18Q$ and $W_4\ge18P$ as well as the first
three rows. The existing two-row inequality gives higher rows.

## Necessary conditions for a high stem

Write $S=A(w)$, $E=A(w\beta)$ for the child with cancelling sign,
$k=o(E)$, and $R=C(w)-S^3$. Use the [response pair](../roots/README.md)
$f,g$ and call a tie high when $\max(f,g)>7m$.

For any clear unit-ending tie, [the threshold proof](../../../lean/WittCarryAtlas/High16/HighThreshold.lean)
gives $f=g=4m+k$ if $2k<5m$. In that range `mirror_of_delay`
exchanges the response orders along complementary paths of arbitrary
finite length. A high stem requires $2k\ge5m$ and, by
[the repeat expansion](../../../lean/WittCarryAtlas/High16/Necessary.lean),

$$
 S^2E\equiv R \pmod{t^{5m}}.
$$

For a **safe** tie $w=zab$ ending in two units, the
[window split](../../../lean/WittCarryAtlas/High16/TwoUnits.lean)
and [defect calculation](../../../lean/WittCarryAtlas/High16/ShortDefect.lean)
give the following necessary conditions from the [paper test](../highroot/README.md).

| Case | Zeroth cutoff | $R$ modulo $t^{6m}$ | Required for high |
|---|---|---|---|
| $z=yc$ with a unit $c$ and $y$ empty or ending in zero | $9m/2$ | $A(y)^{27}$ | $2k=5m$ and $S^2E\equiv A(y)^{27}\pmod{t^{5m}}$ |
| All other $z$ | At least $6m$ | $0$ | $k\ge3m$ |

The ordinary delay bound also holds for clear ties. In the short case
$m=6d(y)$. The [scalar proof](../../../lean/WittCarryAtlas/High16/ShortScalar.lean)
extends the row-two comparison through degree 35. Only multiples 30
and 33 remain after the existing endpoint and off-multiple theorems.
Lean checks their rational binomial coefficients for both signs by
kernel reduction. Substitution and two further unit steps then give
the full defect below $36d(y)$.

The boundary coefficient at $5m$ is outside the necessary comparison.
These theorems do not exclude all solutions of the displayed tests,
settle the $u0b$ converse, or prove all reachable ties safe or clear.

## Replay

All seven new modules compiled with Lean 4.30.0 and Mathlib
`c5ea00351c28e24afc9f0f84379aa41082b1188f`. Direct compilation used a
temporary object directory and the pinned compiled dependencies.
All 27 [axiom reports](../../../lean/Audit16Cutoffs.lean) listed only
`propext`, `Classical.choice` and `Quot.sound`.
The equivalent Lake commands from the repository root are

```sh
cd lean
lake build WittCarryAtlas.High16.ShortDefect
lake env lean Audit16Cutoffs.lean
```
