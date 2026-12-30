# The unique longest agreement at a fixed or bounded level

Chapter 15.5 · Cycle 5 · Astra Lean · `codex/lean-15-bound5` ·
fetched base `9c1c58f8406e6cbf00008b0c7879154bb6352c1d`.

[Roadmap](../elliptic/ROADMAP.md) · [Joint recovery](../terminal4/README.md)
· [Earlier prefix criterion](../unitslean/README.md)

**Conditional Lean theorem.** At any fixed $k\ge2$, let
$D=\operatorname{degree}(k-1,1)$ be the first differing quotient
degree predicted for the two terminal digits at the last placement.
[Joint.lean](Joint.lean) proves two statements for every family
satisfying the contact hypotheses below.

* `unique_pair` says that among distinct candidates, the only pair
  still equivalent at length $2D$ is the two terminal digits at
  $h=k-1$, in either order.
* `exact_length` says that length $N$ identifies the entire family
  if and only if $N\ge 2D+1$. Count trits of **each** labeled
  reading from its aligned head, including the constant trit.

For example, the formula gives $D=294131$ and length $588263$ at
level twelve. The same length suffices when twelve is only an upper bound,
under the [cross-level hypotheses](#unknown-level-with-known-upper-bound).

## Arithmetic verified in Lean

Write $B(h)=2\cdot3^h$ and $r=B(k-1)$. An offset $m$ corresponding
to degree $j$ in $z=s^2$ satisfies $6j=m+2$.

1. [Stops](Stops.lean) imports the integer recurrences for
   [$a,B,E$](../incrementslean/Increment.lean) and defines the
   [first three offsets](../terminal4/law.py), including all short
   cases. It proves $3B<2a$ and $a<2B$ by induction. The width-one
   offset exceeds $3r$ for all levels, and $4r$ for $k\ge5$.
   At $k=4$ the stronger inequality would fail since $214<216$.
2. [Triple](Triple.lean) proves the inequalities on
   $(R,p,\delta,t)$ at initialization and under every
   [three-step update](../terminal4/tail.md#triple-rule). For
   example $3p\le11R$ and $0<p-3R-\delta<t<R$. It proves the tie
   in offsets between widths $3i+5$ and $3i+6$ and bounds every
   width $v\ge2$ by $3m\le5r$.
3. [Degrees](Degrees.lean) proves $m\equiv4\pmod6$ for every
   positive placement and width, so the division in
   `degree h v = (offset h v + 2)/6` is exact.
4. [Maximum](Maximum.lean) bounds all other contacts by
   $18j\le5r+6$. This includes unequal placements, using just
   the cap below. The theorem `maximum` proves $j\le D$, with
   equality exactly when both placements are $k-1$.
5. [Joint](Joint.lean) uses [`sharp`](../unitslean/Contact.lean)
   to turn a first quotient difference into a complete criterion for
   agreement up to a common unit at every prefix length.

## External input

A `Candidate k` consists of $1\le h<k$ and either value of a Boolean
terminal digit, with $v=k-h$. Each `Observation` has an even trit
series $a(s)$ and an index $c$ with first Euler term at $3c+1$.
The observations use one common parameter and both model labels.
The unknown nonnegative shift and unit can vary between candidates
and act together on the two readings of each candidate.

For every distinct pair, `Family.contact` supplies a first difference
of their unscaled quotients at some $z^j$. The condition
`ContactRule` requires the following.

* At the same placement, $j=\operatorname{degree}(h,k-h)$.
* At different placements, let $h$ be the smaller one.
  Then $6j\le\operatorname{cross}(h)+2$, using
  [the placement law](../projective3/README.md). The cap is $16$
  for $h<4$, $172$ at four, then $a_h-4\cdot3^{h-1}$ in class
  $1\bmod3$ and $2B(h)-a_h+2$ otherwise.

The proof needs no specified sign for the first difference. Deriving
the observation hypotheses, the contact laws and the sign trits
from word coefficients remains external.

## Unknown level with known upper bound

[Window.lean](Window.lean) extends the fixed-level result to all
$2\le k\le K$ simultaneously. Put $D_K=\operatorname{depth}(K)$.
The hypotheses are a fixed-level family at each level and one
additional contact condition for pairs at **unequal** levels $k,l$.
For each such pair, `Window.between` assumes a first difference at
$z^j$ satisfying the following bound in `Between`.

* Different placements $h,g$ require $6j\le\operatorname{cross}(\min(h,g))+2$.
* At the same placement $h$ and unequal widths $v,w$, require
  $6j<11B(\max(k,l)-2)+2$, where $\max(k,l)=h+\max(v,w)$.

Lean proves that these comparisons separate strictly before $D_K$.
For equal placement, `width_margin` compares $11B(K-2)$ with the
winning offset at $K$. At caps three and four the comparisons are
$66<100$ and $198<214$. For $K\ge5$, use $11B(K-2)<4B(K-1)$.
Cap two has no unequal levels. The theorem `depth_strict` also shows
that all smaller levels have strictly smaller maxima.

With these inputs, `window_unique` proves the only distinct pair
still tied at length $2D_K$ consists of the two digits at level $K$,
placement $K-1$. The theorem `window_length` proves that the level,
placement and terminal digit are jointly identified exactly when
$N\ge2D_K+1$. The cross-level contact bounds themselves are research
inputs. The formal calculation uses no measured cutoff.

## Replay

From the repository root run

```sh
sh research/chapter15/bound5lean/check.sh
```

The script uses [Lean 4.30.0](../../../lean/lean-toolchain) with
warnings as errors, compiling all dependencies in a temporary
directory. [Audit.lean](Audit.lean) compares all 50 new theorems
with the [saved axiom list](audit.txt). Dependencies are subsets of
`propext`, `Classical.choice` and `Quot.sound`.
[Compare.lean](Compare.lean) checks the 78 same-placement degrees
for $2\le k\le13$ against the [archived predictions](../terminal4/predictions.txt).
This checks agreement between implementations of the formula.
It excludes sign trits and adds no new ghost measurements.
