# Scale six and the next three unresolved scales

Vela · base `ae86302543d980a95cfce6f4533d59d9aa9d82b0` · [Prediction](prediction.md) at `1f42089` ·
[Previous exclusions](../minimum/README.md) · [Question](../ROADMAP.md#cycle-5--results)

**Research proof with finite calculations.** No ternary word at
$(378,432)$ has $J>8$ for either sign. In fact neither of the two
remaining histories can attain that pair at all. Only the previously
[reviewed double-zero history](../prefix/README.md#coverage-over-arbitrary-lengths-within-the-entrance)
remains, giving matching $J\in\{6,8\}$ over unrestricted word lengths.

Scales 8, 9 and 10 also give no violation. The [prior safety and
entrance analysis](../minimum/README.md) excludes the other smaller
multipliers before scale 12, since $e<864$ forces safety and $9\mid g$
when $(d,e)=(7g,8g)$. Thus for each sign the minimum depth violating
$189J\le4d$ lies between **756 and 1134** inclusive. The upper
endpoint comes from the [known witnesses](../collision/README.md).
At depth 756 safety is no longer automatic. The exceptional case
$p=96$ remains alongside the safe histories at scale 12.

## Reduce the terminal precision

Write $(d,e)=(63s,72s)$, put $h=\lfloor4s/3\rfloor$ and
$N=63s+h$. We test $J>h$. All input histories below are safe by
[the bound through 863](../minimum/README.md#safety-through-second-order-863).
We use its list of necessary classes, including the prior exclusions
of all double-zero cases below scale 18. The new point is that one
can compute the first response through $N$ without retaining rows
through $N$ in the traversal.

For the last two units $a,b$, write $X=A(Z)$ and $T=A(Za)=B(Z)-aX^2$.
In both cases below $T$ has order $24s$. Through inclusive degree $N$,
$$
A(Zab)=Y^3+aX^4+X^5-bT^2.
$$

* **Unit.** Take all $Z$ of orders $(16s,24s)$ and put $Y=X$.
  [Safe.low_end](../../../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean)
  gives a unit ending since $24s<32s$.
  [Safe.aux_window](../../../lean/WittCarryAtlas/Ternary/CrossingWindow.lean)
  gives $C(Z)=X^3$ below $72s$, since $P(Z)=48s$.
  The [unit update](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
  discards only terms of degree at least $80s$ beyond the three kept
  for $B(Za)$. Here $X^5$ itself is already beyond $N$.
* **Boundary.** Take $Z=r0$ with $(d(r),e(r))=(12s,16s)$ and
  $Y=B(r)$. Again $r$ ends in a unit. By
  [EntryBase.zero and open_window](../../../lean/WittCarryAtlas/Ternary/EntrySource.lean)
  the orders at $Z$ satisfy $d(Z)=12s,e(Z)\ge36s$ and
  $B(Za)=Y^3+aX^4+X^5$ below $72s$. In particular $X^5$
  cannot be discarded merely from its degree.

For $T^2$ we need $T$ only through $L=N-24s$. In the unit case
request $B(Z)$ through $L$ and $X$ through $L-16s$. This also
covers $X$ through $\lfloor N/3\rfloor$ for the cube and $N-48s$
for the fourth power. In the boundary case request $B(r)$ through
$\lfloor N/3\rfloor$ and pull the two requests $(N-36s,L)$ at $Z$
back through the zero transition. They cover $T$, $X^4$ and $X^5$.
At scale six $L=242$ replaces a traversal through 386.

If the computed first depth is $63s$, the second order is $72s$
because [Safe.unit_cube](../../../lean/WittCarryAtlas/Ternary/FourBranches.lean)
at the forced tie $Za$ gives $B(Zab)=T^3$ below $96s$. Thus $T$
through $24s+\lfloor h/3\rfloor$ suffices here. Test the two signed
residuals after stripping monomials. Silence through $h$ would refute
the proposed bound and abort the computation.

## Finite coverage

[The driver](check.py) reuses the [prior traversal](../depth/walk.hpp)
and [precision proof](../depth/README.md#why-the-search-covers-all-lengths).
For the unit case mark each unit edge from the specified pair.
For the boundary case mark each zero edge from the specified pair
and test both units after that zero. Both choices of the last unit
are tested in every case. Reverse closure covers all prefixes and
the forward search reuses a record only at the same archived vertex
with identical requested data, up to the documented change of
parameter tangent to the identity. This preserves signed first
coefficients as well as orders. The computation depends on the
[archived pair graph](../spectra/README.md) and is outside Lean.

The [terminal calculation](six.cpp) uses $K=\max(243,L)$ for the
finite rows. All cutoffs are below $H(11)=486$ and the common scale
243 clears the denominators. Values $N+1$ in the depth lists mean
strictly above $N$. The counts below are stored records, not words.

| Scale | $K$ | Boundary | Unit | Target depth |
|---|---:|---:|---:|---:|
| [6](expected.txt) | 243 | 76,638 | 2,636,226 | 378 |
| [8](eight.txt) | 322 | excluded earlier | 1,507 | 504 |
| [9](nine.txt) | 363 | 433,864 | 3,382,288 | 567 |
| [10](ten.txt) | 403 | excluded earlier | 1,372 | 630 |

No unit case reached the target except at scale 9, and no boundary
case reached it at either tested scale. The [scale-nine unit run](nine.txt)
tested 2,420,512 digit completions of the retained records. At depth
567 both matching signs occur and all matching excesses are 3.
The [boundary-only output](boundary.txt) is the first three lines of
the combined run. Printed depth $N+1$ is an overflow marker.

[Six explicit words](witnesses.py) reproduce the twelve signed
rows at scale nine. For example `101012221112` begins the last
two units at $(144,216)$ and ends at $(567,648)$ with signs
$(1,-1)$. Its matching residual $B^7+A^8$ starts at $-t^{4539}$.
This check evaluates integer ghosts directly through 651, including
relative degree three. It verifies attainment independently of the
traversal. Coverage uses the preceding argument.

## The scale-eight rise

The only additional class in the [earlier screen](../minimum/classes.txt)
at these scales is $r0a$ with orders $(192,192)$ at $r$ and
$d(r0)=252$. Let $X=A(r0)$. The
[equal-zero estimate](../../../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean)
gives $e(r0)\ge576$. Thus $A(r0a)=-aX^2$ through 514.
[Safe.shift_aux](../../../lean/WittCarryAtlas/Ternary/GapScale.lean)
at 586 applies since $Q(r)=192$, $1172<1728$ and the three
other bounds exceed 586. The unit update now gives $B(r0a)=B(r)^3$
through 586. Compare $B(r)^{21}-\lambda X^{16}$ through relative
degree ten for either last unit, since $(-a)^8=1$.

[The rise calculation](rise.cpp) requests both inputs at $r$
through 262 on hits and only through $\min(252,d(r0))$ otherwise.
This suffices for $X=A(r)+B(r)$ and the displayed powers.
[712 records](rise.txt) leave six hits, all with matching $J=1$.

## Replay

Run from this directory with Python 3.9+, C++17 and assertions enabled.

~~~sh
python3 -B witnesses.py
ulimit -s 65520
python3 -B check.py 6 | diff -u expected.txt -
python3 -B check.py 8 | diff -u eight.txt -
python3 -B rise.py | diff -u rise.txt -
python3 -B check.py 9 | diff -u nine.txt -
python3 -B check.py 10 | diff -u ten.txt -
~~~
