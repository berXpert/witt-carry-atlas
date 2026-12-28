# One extra trit at ten units and the negative window at fourteen

Vela · base `b07326cf07698c62ecdac07ba757fba690ab5d31` ·
[Forecast](prediction.md) at `44fe96f` · [Second forecast](joint-prediction.md) at `10e3955`

Use any initial zeros, five arbitrary units, one zero and units
$b,a,c,p,q,i,j,f,g$ in order, stopping at ten, twelve or fourteen
units. Put $x=-b$, $z=b-a$, $s=z-p$ in $\mathbf F_3$. All degrees
are absolute unless explicitly stripped. Use [cycle 36](../contact36/README.md)
for ties, graph windows and transfer.

## Minimal supplement to a projected orbit

Stop after q, assume $s\ne0$ and supply x,s. The task is to store
the future function returning the twelve-unit depth h and H trit
for $i=-s$ and either j. These are all tie continuations by one
pair. The centered trit is obtained by multiplying by $(s-i)x$.
No recognition or longer horizon is included.

Given the projected H orbit below 2592, **one extra trit is
necessary and sufficient** for signed prediction or for storing
the two depths together. Use
$$
 H[2268]=xs+E[756],\qquad E=sB-A^2.
$$
Indeed $H=A^5B+E^3$ in this window and A,B,E have orders at least
324,648,756. Hence both readings survive arbitrary invertible
substitutions over the base field, even independently, since the
minimal degrees are even. Both are erased by projection. They
require access to an unprojected lift. The leading signs and all
reported child hits also have even degrees.

[The census](compare.py) uses the complete [cycle 38](../contact38/README.md#what-the-parent-can-predict)
jets for $320\cdot32\cdot24=245760$ parents, including the fixed
state at 319 initial zeros. It deduplicates only identical H within
a fixed suffix. By [K2](../contact-class/k2/README.md#1-full-projection-and-change-of-parameter)
the projected tangent orbit is the first noncube degree and its
trit. Allowing either linear sign forgets that trit at odd degrees.
The [output](compare.txt) counts keys by number of different future
functions, first without and then with the extra reading. Depth and
signed counts agree.

| Action | One future | Two | Three | Refined keys, all unique in answer |
|---|---:|---:|---:|---:|
| Tangent | 70 | 10 | 10 | 120 |
| Arbitrary invertible | 64 | 8 | 8 | 104 |

Within each original key different extra trits give different
futures since the total refined counts attain the weighted sums.
Even replacing the extra reading with the first nonzero H trit
at 2268 or 2376 fails (last column of the output).

[Integer controls](audit.txt) give a lower bound with $x=2,s=1$
and common projected tangent head $(2459,1)$.

| Parent | Extra trit | Append 21 | Append 22 |
|---|---:|---|---|
| `11111012112` | 1 | 6804,1 | 6804,2 |
| `11111012211` | 2 | 7128,1 | 6804,1 |
| `11111012212` | 0 | 6804,2 | 7128,2 |

Three states are necessary even if 21 is already known for signed
output. For just one depth after revealing the pair, two states
suffice as unrestricted answers because only two depths occur.

## What simultaneous substitution retains

Return to the [cycle 38 pair](../contact38/README.md#what-the-parent-can-predict),
`12221012112` with twenty initial zeros and `12221012212` with
nineteen. Taking H below 2592, E and B below 972, A below 648,
the projected tangent heads for H,E,A are respectively
$(2458,1),(838,1),(514,2)$ for both. B already splits at visible
degrees 910 and 955. The raw auxiliary C agrees with $A^3$ below
1944 by cycle 36, so projection of C gives nothing at this cutoff.
Raw C there recovers A below 648 equivariantly.

**Both projected pairs (H,E) and (H,A) split under simultaneous
substitution**, including either linear sign. Differentiation
annihilates all discarded cubes. The common chain factor cancels
in the quotient of derivatives. Thus the quotient transforms by
ordinary substitution. [Direct division](audit.py) gives
$$
 dH/dE=t^{1620}+t^{1674}+u t^{1692}+O(t^{1693}),\qquad
 dH/dA=2t^{1944}+u t^{2016}+O(t^{2017})
$$
with $u=1,0$ respectively. The shortest available relative length
is $\min(2592-2458,972-838,648-514)=134$. Lower powers
1620,1674,1944 can first change at increments 81,27,243 by
Frobenius, and all displayed powers are even. This proves
invariance of these distinguishing coefficients on these orbits.

A weaker shortcut fails. [Divide](ratio.inc) when the stripped
visible H,E orders agree (strip 2268 and 648), retaining just
the first noncube term of the quotient and the projected H head.
[Checking](ratio.py) all parents gives [163840 visible, 20480 clipped,
61440 unaligned](ratio.txt). The unaligned cases are excluded
from this division test. Even among visible ratios, `11111012211`
and `11122012212` share signs, H head $(2459,1)$ and ratio head
$(1739,1)$ with distinct extra trits 2 and 0. Thus their futures
differ. This does not establish equality of the full joint orbits.
Global sufficiency of projected (H,E) under one common substitution
remains open.

## Fourteen units

Put $M=1458$, $D=486$, $t=s-i-f$. Every tie ($t\ne0$)
hits below $15M=21870$, contrary to the forecast. Counts are over
the last nine units for each fixed earlier history.

| Twelve-unit parent | 20412 | 21384 | 21708 | 21816 |
|---|---:|---:|---:|---:|
| Tied | 102 | 50 | 8 | 0 |
| Nontied | 136 | 28 | 12 | 16 |
| Offset r | −1458 | −486 | −162 | −54 |

[The list](fourteen.txt) records digits, parent tie, h and H trit.
Multiply by tx for the centered trit and use $J/d=(9+r/M)/378$.
The [K5](../contact-class/k5/README.md) memory result assumes
0–4 initial zeros and nine uninterrupted units at its cut, then
specified odd stops. Neither its cut nor its decoder applies here.

**Proof of precision.** Measure weight by $P=A_6$ of absolute
order 36 and leading trit x. At ten units strip $P^d,P^{2d}$
from A,B respectively with $d=9$. Retain relative weights strictly
below $d/2$. [Cycle 38](../contact38/README.md#reduction-to-80-small-polynomial-calculations)
gives, with $l=a-cz^2$,
$$
 X=1+(l+p-qs^2)P^3+pl(1+qs)P^4,\qquad Y=s+plP^3.
$$
For either pair $(u,v)=(i,j),(f,g)$ set $U=Y-uX^2$ and update
$$
 (X,Y)\longmapsto (X^3+P^d(uX^4-vU^2),U^3),\qquad d\longmapsto3d.
$$
These are the [unit-pair formulas](../support/README.md#support-lemma)
with $2m=36d$ in absolute degrees. Only the order bounds are
needed. The intermediate second response is accurate below weight
$4.5d$ and the final second below $7.5d$. Input errors move to
relative weight at least $1.5d$ by cubing or the shift d.
This works even when the second constant vanishes. Relative lengths
are consequently 5,14,41 for the polynomial representatives.

At $d=81$ strip $P^{567}$ from H. The discrepancy
$F=tY-X^2$ starts at relative weight at least 27 by cycle 36.
The stripped graph below relative weight 40.5 is
$$
 X^5Y+P^{-81}F^3.
$$
Unknown F terms enter at or above $3(40.5)-81=40.5$.
[Polynomial arithmetic](fourteen.py) checks all 512 strings,
selects the 352 ties and finds a nonzero coefficient in every case.
A first term at k with trit v gives $h=36(567+k)$ and trit
$v x^{567+k}$. Seven direct integer-ghost controls cover every
nonempty table cell through response degree 8747.

## Replay

From here with Python 3.9+, C++17, GMP and assertions enabled,
reuse cycle 37 rows and cycle 38 parents if available. The sed
step replaces only the output statement of the existing parent
reader. The audit logs projected heads H,E,A,B and raw readings
H[2268],E[756], stripped ratio terms through offset 72, both children
and the seven final checks.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B fourteen.py | diff -u fourteen.txt -
python3 -B ../contact37/rows.py "$tmp/rows"
c++ -O3 -std=c++17 ../contact38/parent.cpp -o "$tmp/parent"
"$tmp/parent" "$tmp/rows" > "$tmp/parents"
python3 -B compare.py "$tmp/parents" | diff -u compare.txt -
sed '/std::cout.write/ {
r ratio.inc
d
}' ../contact38/parent.cpp > "$tmp/ratio.cpp"
c++ -O3 -std=c++17 "$tmp/ratio.cpp" -o "$tmp/ratio"
"$tmp/ratio" "$tmp/rows" > "$tmp/ratio.dat"
python3 -B ratio.py "$tmp/ratio.dat" "$tmp/parents" | diff -u ratio.txt -
c++ -O3 -std=c++17 ../contact38/ghost.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/fast"
python3 -B audit.py "$tmp/ghost" "$tmp/fast" | diff -u audit.txt -
~~~

Research argument and finite checks only. No assertion about
other zero positions, unrestricted continuations or Lean verification.
