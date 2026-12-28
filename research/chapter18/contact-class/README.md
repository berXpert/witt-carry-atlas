# K1 · Contact as a filtered graph obstruction

Foundations for *Synthetic Cohomology of Witt Carries III* ·
[Roadmap](ROADMAP.md) · [Forecast](prediction.md) · [Replay](replay.py) · [Output](expected.txt)

**Research theorem conditional on the chapter response windows.**
At the prescribed 8/7 entrance, a relative Frobenius obstruction
detects contact up to the transfer cutoff. On the established record
families even a quotient by iterated Frobenius suffices. The required
number of iterations for that quotient grows with level. A common
pair need not act on the relative class alone.

## 1. What is measured

Work over $k=\mathbf F_3$. After any initial zeros and $2j+1$
units, $j\ge2$, put $M=3^j=3D$. Take the first two responses A,B.
By [support](../support/README.md), $x=A_{2M}\ne0$, and B starts
no earlier than $4M$. A **tie** means $s=B_{4M}\ne0$.
Measure
$$
 g=s(A+B),\quad \epsilon=sx,\quad E=sB-A^2,\quad V=g^5(g^2+E).
$$
The relative gaps $2D$ imply $\operatorname{ord}E\ge14D$.
The problem is to solve the simultaneous equations $u=E$ and
$-u^3=V$ to increasing precision. Forgetting the first equation
allows the cube root to vary freely.

Write $J_L=k[[t]]/(t^L)$ with exclusive precision. At $q=\lceil L/3\rceil$
use the complex in degrees zero and one
$$
 K_L=[J_q\xrightarrow{u\mapsto(u,-Fu)} J_q\oplus J_L],
 \qquad Fu=u^3.
$$
Two pairs differ by a boundary precisely when they differ by
$(u,-Fu)$. Take $\kappa_L=[(E,V)]$. Truncate all factors to the
indicated precisions. Filter by kernels of reduction to smaller
precisions i, using $\lceil i/3\rceil$ on both root factors
(with zero jets at i zero). This is the quotient filtration with
orders weighted 3 and 1. Indeed the unique representative with
first entry zero is $(0,H)$ where
$$
 H=V+FE=g^7+g^5E+E^3.
$$
Thus $H^0=0$ and $H^1\simeq J_L$ as filtered spaces. This split
description is a limitation and gives a direct proof of strictness.
The depth h is the first degree detected, equivalently the largest
$i\le L$ at which the obstruction still vanishes. No contact or
final-word measurement enters the differential or the filtration.

### How much Frobenius information is needed?

For $b\ge1$ allow the extra boundaries $(0,F^b v)$ from
$J_{\lceil L/3^b\rceil}$. The resulting $H^1$ is
$Q_b=J_L/F^b J_{\lceil L/3^b\rceil}$. At $b=1$ this is exactly
[Paper I](../synthetic/README.md) applied to V or H. The kernel
of $Q_{b+1}\to Q_b$ is the Paper I quotient at
$\lceil L/3^b\rceil$ embedded by $F^b$, multiplying depths by
$3^b$. This follows by injectivity at the stated precisions.
The tower loses constants throughout, harmless for H of positive
order. By the monomial basis a finite leading degree h survives
**exactly when** $3^b\nmid h$. Equivalently the
[polar dual](../duality/README.md) of the relative presentation
consists of $(C\eta,\eta)$ by transposing the boundary, with
$C^b\eta=0$ for the extra quotient. Here C denotes Cartier only
in this paragraph.

All maps commute with common substitution of an order-one series
f. Indeed Frobenius commutes with substitution and x,s are unchanged
by their even degrees. Hence depth is intrinsic to the measured
arc with its scale. The leading scalar changes by
$\operatorname{lc}(f)^h$. Only its graded line is canonical in
odd degree. No splitting into individual nonleading coefficients
is asserted to be natural.

## 2. From depth to contact

Take $L=16M=48D$. We have $h\ge14M$. Append `0211022` for
$s=1$ or `0122011` for $s=2$, then `00cc` for either unit c.
The [transfer](../contact11/README.md) gives $(d,e)=(378M,432M)$.
If $h<L$, write $r=h-15M$. Then
$$
 J=h-6M=9M+r,\qquad \boxed{J/d=(9M+r)/(378M)}.
$$
If the class vanishes at L, only $J\ge10M$ follows.
Equivalently $U=E/g^2$ gives
$H=g^6(1+U)(g+U^3/(1+U))$. The graph difference has order
$3M+r$ when detected, since $1+U$ is a unit. The centered
series $C=\epsilon t^{-15M}H$ starts at or above $-M$.
The normalized difference trit is $-C_r$, and the coefficient
in the final $B^7+cA^8$ at excess J is $cC_r$ by the transfer's
factor $-c$. These signs use the original parameter.

For the explicit [word row](../blocks/README.md#the-row-and-its-valuation)
write $A/t^{2M}=x+t^M p$, $B/t^{4M}=s+t^M q'$ and $Tf=f^3$.
The [linearization](../contact13/README.md) gives
$$
 C=t^{-M}+(-x+sT)p+(s+xT)q'\pmod {t^{M/3}}.
$$
Indeed its relative tails are $xt^M p,st^M q'$ below $4D$,
and multiplication by $\epsilon$ converts the cubic part into
$sTp+xTq'$. This includes the injection at $-M$.
Outside that row window use the polynomial.

For nine units followed by $N\ge6$ pairs put $n=M/729=3^{N-2}$.
[Eligibility](../contact32/README.md) requires two reverse losses,
zero first constant of the primitive row and matching seed trit.
It is a separate restriction on continuations. Negative silence
requires every $C_i$ for $i<0$ to vanish. Only then does the first
nonnegative hit give r. In units of n a first offset R gives
$(6561+R)/275562$. The open decoder window $R<54$ lies inside
the linearization window $R<243$.

**Record corollary.** For the [28 families](../contact16/README.md)
with oriented `2211` insertions and the [initial-zero winners](../contact26/README.md),
$r=51n$, $C_r=1$ and $J/d=1102/45927$.
Here $h=(15\cdot729+51)3^{j-6}$ has 3-adic valuation $j-5$.
Consequently $Q_{j-4}$ is the first quotient in this tower with
the correct depth on every such word at level j. No fixed b
preserves these leading terms along unlimited insertion. This is
a claim about filtration, leaving possible nonlinear decoders open.

## 3. Two failures on actual histories

At $M=6561$ all three rows have $x=s=2$. The replay uses direct
integer ghosts through $6M-1$ and compares the polynomial against
the entire centered row below $M/3$.

| Units | r | Normalized trit | J/d |
|---|---:|---:|---:|
| `11121112111121222` | 243 | 2 | 122/5103 |
| `11121112112121222` | 459 | 2 | 1102/45927 |
| `11221112112121222` | 459 | 2 | 1102/45927 |

At $L=15M+460=98875$ all projected H classes are zero.
Even adding Paper I's projected E at $5M+460$ gives three zeros.
Both contact depths are strictly inside the observed window.
At full precision the stronger collision fails. All have H
visibility 98900 and E visibility 33290, but the first two projected
series differ at 98954 and 33344 respectively. This refutes
same-cutoff recovery and full-window visibility alone.

At $M=9$, `011111` and `0011111` have the same x,s and the
same **entire** $\kappa_{144}$. Append `11`. At scale 27 the
first difference in C is at offset 10 with coefficients 0 and 2
(absolute degree 415 below 432). Thus even the full transfer jet
with signs does not determine the next full class. This example
distinguishes classes, without claiming unequal child depths.

## 4. Transport with measurements retained

There is a composable replacement. At scale m keep A below
$3m+\delta$ and B below $5m+\delta$, with a fixed integer
$0\le\delta\le3m$. Allow a zero second trit in intermediate
states. At a tie these data evaluate the graph class below
$15m+\min(\delta,m)$. Indeed if the surplus used is l,
g is known below $3m+l$, E below $5m+l$, so errors in
$g^7,g^5E,E^3$ start at least at $15m+l$.

For a pair a,b use the [two-step windows](../realize/README.md#two-unit-steps)
$$
 Y=B-aA^2,\quad X=A^3+aA^4+A^5-bY^2,\quad W=Y^3+bY^4.
$$
Return X below $9m+\delta$ and W below $15m+\delta$.
These fit the $12m,18m$ bounds. Y is known below $5m+\delta$.
The cube errors start at $9m+3\delta,15m+3\delta$.
The fourth and fifth powers of A have errors starting at
$9m+\delta,11m+\delta$, the square of Y at $9m+\delta$,
and its fourth power at $17m+\delta$. Thus the output has the
same surplus at scale $3m$. Reduction to any smaller surplus and
common substitution commute with every step. Induction handles
all paths. The available absolute surplus stays fixed while its
fraction of the scale shrinks.

More formally, on each response state space take functions into
each term of $K_L$ with pointwise differential. For fixed L,
precomposition with a pair is a filtered chain map from child
observables to parent observables, also for the extra boundaries.
Pull back on the preimage of the child tie locus. Composition
reverses path order and commutes with precision reduction.
Evaluating the pulled-back section computes the child's class.
This distinguishes transport of observables from descent on
individual class values, which failed above.

## 5. Controls and reproduction

The [replay](replay.py) uses [reverse rows](../contact25/tails.py)
and [cycle 31 corrections](../contact31/wide.py) with direct
nine-unit ghosts through 458 for the longer words. It checks all
negative slots separately. Only integral hits through 53 are
needed here. It checks both block seeds `122211211112112121222`
and `211112122221221212111`, and the 66 listed winners for
$N=6,7,8$ with zero or one initial zero. Arbitrary zero counts and
induction rely on the cited research arguments.

| Labels and suffix | Signed nonnegative hits in units n | Actual first offsets in units n |
|---|---|---|
| 0, 1 · `112211` + `2211` twice + `112111121222` | (27,1), (27,1) | −729, 27 |
| 14, 46 · `112112211221212111` | (18,1), (18,2) | 18, 18 |
| 0, 1 · `1121211221212111` | (0,1), (0,2) | −729, −729 |

Using [cycle 34 labels](../contact34/README.md), the first
[cycle 33](../contact33/README.md) control gives $4/189$ versus
$122/5103$ with identical hit and suffix. The final control shows
that distinct signed hits can accompany the same contact.

Run here with Python 3.9+, C++17, GMP and assertions enabled.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B replay.py "$tmp/ghost" | diff -u expected.txt -
~~~

The replay also compares three two-pair updates with fresh ghosts
at both steps. All results here are research arguments or finite
checks. No Lean theorem or independent review is claimed.
