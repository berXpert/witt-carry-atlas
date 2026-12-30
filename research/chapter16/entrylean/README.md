# Which prefixes can give a high short stem?

Astra Lean · Chapter 16 cycle 29 · Base `3ab0fc8c66effa88267fb48eab5a14f7fac682cc`

**Lean now reduces a high short stem with a unit-ending predecessor
to three possible ratios.** The boundary $4/3$ remains separate.
Above it, the only candidates have ratio $5/3$ or $14/9$ and must
pass polynomial tests on the predecessor alone. A further obstruction
can rule out every continuation of a given first sign, however many
pairs follow.

## Scope

Let $s=v0pab$ be a safe ternary Witt tie with $v$ ending in a unit
and $p,a,b$ units. Write $x=d(v)$, $h=e(v)$, $T=A(v)$, $U=B(v)$ and
$\tau,\upsilon$ for their respective leading coefficients.
High means that at least one of the [two responses](../boundarylean/README.md)
has order strictly above $7d(s)$. [Safety](../cutoffslean/README.md)
excludes completed exceptional zero edges on this word. No global
absence of exceptional zeros is assumed.

The [theorem `Entry.alternatives`](../../../lean/WittCarryAtlas/High16/EntryTest.lean)
proves that a high $s$ requires either $3h=4x$ or one of the two rows
below. The rows describe the signs and **necessary** tests when $3h>4x$.
Here $O(N)$ means all coefficients of degrees strictly below $N$ vanish.

| Ratio | Required signs | Required comparison | Support of $T$ |
|---|---|---|---|
| $3h=5x$ | $a=b=-p$, $\upsilon=-\tau$ | $T^5+U^3=O(6x)$ | Below $2x$ only multiples of three |
| $9h=14x$ | $a=-p$, $b=p$, $\upsilon=-p$ | $U^9+pT^{14}-pT^{13}U-T^{10}U^3+T^{15}=O(15x+1)$ | Below $h$ only multiples of nine |

The last $T^{15}$ term matters because the second comparison includes
degree $15x$. Discarding all terms starting at $13x+h$ recovers the
[earlier comparison](../precursor28/short.md) below $(14+5/9)x$.
In particular, an exponent restriction on $T$ alone is insufficient
to assert that an entry passes.

The prefix $v$ may have any positive final run of units. In the Lean
namespace `High16.Entry`, `Entry v p` packages safety of $v$, its unit
ending, $3h>4x$ and $p\ne0$. This includes the stripped entries of the
[unit-pair argument](../precursor28/README.md) and their extensions.

## A single comparison through degrees below $16x$

Set
$$
\begin{aligned}
 X &= T+U,\\
 M_0 &= T^3-TUX-pX^2,\\
 J_0 &= U^3+T^4U,\\
 L_{p,b}(M,J)&=J^3+(1+pb)M^7+bM^5J+bpM^3J^2.
\end{aligned}
$$

For **either** row, [`Entry.prefix_match`](../../../lean/WittCarryAtlas/High16/EntryJets.lean)
also requires
$$
 L_{p,b}(M_0,J_0)-X^{15}=O(16x).
$$
[`Entry.contracted_restriction`](../../../lean/WittCarryAtlas/High16/EntryTest.lean)
derives the whole set of restrictions from passing the cycle 28
contracted test at $10x$, including its order, support and endpoint
checks. Conversely, failure of any required test excludes that stem.

### How the proof works

1. The zero and unit scales at $v0p$ imply $4x\le3h$ already at
   a tie. Above equality the zero retains depth $x$. Put $z=v0p$,
   $M=A(z)$, and $J=B(z)-pM^2$. The [prefix calculation](../../../lean/WittCarryAtlas/High16/EntryPrefix.lean)
   gives $J=J_0+O(6x)$ and $M=M_0+O(4x)$. Thus $z$ is a tie of
   depth $2x$ with delayed sign $p$. The [unit transitions](../../../lean/WittCarryAtlas/High16/EntrySigns.lean)
   force $a=-p$, $d(za)=4x$, $d(s)=6x$, and delayed sign $-p$ at $s$.
2. The [ninth-power comparison](../../../lean/WittCarryAtlas/Residue16/Lift.lean)
   now works below $6x+3h$ when $h\ge x$. The [two shifts](../../../lean/WittCarryAtlas/Residue16/Bridge.lean)
   also require the cutoff in row two and the scalar cutoff $12x$.
   These bounds give $C(z)=M^3+O(10x)$. If $N=A(za)$, then
   $N=J-pM^2$ and $S=A(s)=M^3-pM^4-bN^2+O(10x)$.
3. The delayed child $E$ at $s$ satisfies $E=N^3+pS^2+O(16x)$.
   [Expansion](../../../lean/WittCarryAtlas/High16/EntryResponse.lean)
   gives $E=L_{p,b}(M,J)+O(16x)$. Substituting $M_0,J_0$ preserves
   this cutoff. Also $S^2=X^{12}+O(14x)$. High forces $o(E)=15x$
   and $S^2E-X^{27}=O(30x)$. Subtract the square error and cancel
   $X^{12}$ to get the stated $16x$ test.
4. [Comparing orders](../../../lean/WittCarryAtlas/High16/EntryWords.lean)
   leaves only $3h=5x$ for $b=-p$ and $9h=14x$ for $b=p$.
   In the [equal-digit case](../../../lean/WittCarryAtlas/High16/EntryEqual.lean)
   set $K=J_0+X^5$. The comparison becomes $K(K^2+X^{10})=O(16x)$.
   The second factor has exact order $10x$ since a ternary square
   cannot equal $-1$. In the [opposite-digit case](../../../lean/WittCarryAtlas/High16/EntryOpposite.lean)
   the seventh power contributes $T^{15}$ in addition to the two
   terms from $-pX^{14}$. Combining with $-X^{15}$ gives the sign
   in the table.
5. The [support proof](../../../lean/WittCarryAtlas/High16/EntryGrid.lean)
   multiplies by the conjugate difference. This compares $T^{10}$
   to $U^6$, or $T^{28}$ to $U^{18}$. In each case all but one
   factor of $T$ form a power supported on the required grid.
   Polynomial contraction commutes with multiplication by such an
   expanded polynomial. Cancelling it leaves the claimed support.

## A permanent obstruction along unit pairs

Start from any safe unit-ending $v$ in the closed interval
$14x\le9h,\ 3h\le5x$. Fix a unit $i$. Say $i$ survives if some
unit $c$, some further even-length word $l$ of units, and some
$p,a,b$ give a high tie at $(vicl)0pab$.

* [`band.survival_support`](../../../lean/WittCarryAtlas/High16/EntryRun.lean)
  proves that survival forces $A(vi)$ to have only multiples of
  three as exponents below $4x-h$. A failed sign thus excludes both
  choices of $c$ and all remaining unit pairs.
* `band.two_signs` proves that if both signs survive, $T$ has only
  multiples of three as exponents below $3x-h$.
* `equal_sign_exclusion` separately rules out every even-length
  unit extension of a $5/3$ prefix with $\tau=\upsilon$, including
  the empty extension. The [band recurrence](../../../lean/WittCarryAtlas/Ternary/TrapRuns.lean)
  preserves the two signs and the ratio.

For the first assertion put $Y=A(vi)$, and let $n=o(Y')$ where the
prime denotes formal differentiation. If $n+h+1<4x$ then the
[one-pair estimate](../../../lean/WittCarryAtlas/High16/EntryPair.lean)
at $w=vic$ gives
$$
 o(A(w)')=h+n,\qquad o(B(w)')\ge 3x+h+n+1.
$$
Indeed the first update is a cube minus $cY^2$ below $4x$ and
the second is $Y^3+cY^4$ below $7x$. Cubes have zero derivative.
The new depths are $(3x,3h)$. The resulting obstruction persists
because the next square derivative has order exactly $3x+h+n$,
strictly before the derivative of $B(w)$. It contradicts the
support requirements at every later candidate. Subtracting the
two signed tests proves the second assertion.

The full [one-path argument](../precursor28/README.md), including
repeated division of both input windows by three, remains separate.
The Lean results impose no length bound and use no census data.
They do not exclude every solution of the prefix equations. The
$4/3$ boundary, zero-ending prefixes, ordinary windows and the
universal converse remain open here.

## Verification

Eleven new Lean modules and the two changed residue modules compiled
with Lean 4.30.0 and Mathlib `c5ea00351c28e24afc9f0f84379aa41082b1188f`.
Direct compilation used temporary object files and cached dependencies
from the integrated cycle 28 sources. Both original residue theorems
retain their prior statements. All 49 [axiom reports](../../../lean/Audit16Entry.lean)
listed only `propext`, `Classical.choice` and `Quot.sound`.
The equivalent Lake commands from the repository root are

```sh
cd lean
lake build WittCarryAtlas.High16.EntryRun
lake env lean Audit16Entry.lean
```
