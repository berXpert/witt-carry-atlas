# The high-side test at degree five times the depth

Astra Lean · Chapter 16 cycle 28 · Base `a1c86cb4ac6fd8a155f387da746fe0c1adb42bba`

Let $w$ be a ternary Witt word with $d(w)=m$ and $e(w)=2m$.
Set $S=A(w)$, $\alpha=[t^m]S$, $\beta=[t^{2m}]B(w)$ and
$E=A(w\beta)$, with $k=o(E)$. The responses are
$F=A(w0(-\beta)(-\beta))$ and $G=A(w0\beta\beta0)$, of orders $f,g$.
High means $\max(f,g)>7m$.

## An exact test

The [Lean theorem `Covered.sides`](../../../lean/WittCarryAtlas/High16/Boundary.lean)
requires the two exclusive cutoffs $2W_0\ge9m$ and $W_1\ge8m$.
The [previous induction](../cutoffslean/README.md) supplies both
for every safe tie, and for every clear unit-ending tie.
These hypotheses concern only the word under test.

Let $R=C(w)-S^3$. Take **any** polynomial $r$ agreeing with $R$
in degrees below $6m$. In particular, one can always take $r=R$.
Compute
$$
D=S^2 E-r,\qquad c=[t^{5m}]D.
$$

| Test | Consequence |
|---|---|
| First mismatch at $\ell=o(D)<5m$ | $f=g=2m+\ell$ |
| Agreement below $5m$ and $c=\alpha$ | $f>7m$ and $g=7m$ |
| Agreement below $5m$ and $c=0$ | $g>7m$ and $f=7m$ |
| Agreement below $5m$ and $c=-\alpha$ | $f=g=7m$ |

The first row is [`Covered.unmatched`](../../../lean/WittCarryAtlas/High16/Below.lean).
For the other rows `Covered.heads` gives the two coefficients at
$7m$ as $c-\alpha,c$. The zero polynomial is allowed in the agreement
test. For every non-high tie with just the [cycle 26](../windowslean/README.md)
cutoffs, `Tie.mirror_of_not_high` exchanges the two final orders
on complementary paths of arbitrary finite length.

## Why the endpoint works

The [polynomial expansion](../../../lean/WittCarryAtlas/High16/NormalForm.lean)
and [word identities](../../../lean/WittCarryAtlas/High16/WordNormal.lean)
give a stronger comparison below $8m$. In the next display use $r=R$ and
$Q=E^3+\beta S^5 E$. Then

$$
\begin{aligned}
 F &\equiv S^2(D-S^5)+Q+SER,\\
 G-F &\equiv S^7+\beta S^3D \pmod{t^{8m}}.
\end{aligned}
$$

These formulas hold under `Tie` alone. Dropping $SER$ or $\beta S^3D$
at this precision before checking the orders would leave a gap.
For a [match below $5m$](../../../lean/WittCarryAtlas/High16/Matched.lean),
the stronger cutoff gives $2o(R)\ge9m$ and hence $2k\ge5m$.
Now both terms vanish below $8m$. We can replace $R$ by any allowed
$r$ in $D$, and obtain

$$
 F\equiv S^2(D-S^5)+Q,\qquad G\equiv S^2D+Q\pmod{t^{8m}}.
$$

Since $2o(Q)\ge15m$, it does not affect degree $7m$. The leading
coefficient of $S^2$ is one, and that of $S^5$ is $\alpha$.

## Last two digits both units

Write $w=zab$ with $a,b$ units and assume safety. The
[case theorems](../../../lean/WittCarryAtlas/High16/RootCases.lean)
complete the endpoint step in the [two-unit paper test](../highroot/README.md).

* In the ordinary window, take $r=0$. The fast side is high exactly when
  $k=3m$ and $[t^{3m}]E=\alpha$. The companion is high exactly when
  $k>3m$. Checking the weak inequality alone misses the sign test.
* In the short window $z=yp$ with $p$ a unit and $y$ empty or ending in
  zero. Put $x=d(y)$ and $X=A(y)$. Here $m=6x$ and $r=X^{27}$.
  One can use the table directly or the smaller test below.

### A support obstruction and a smaller equivalent test

For **either** window, [`two_unit_support`](../../../lean/WittCarryAtlas/High16/TwoUnitSupport.lean)
proves that every nonzero coefficient of $S$ below $5m/3$ and of
$E$ below $3m$ must have exponent divisible by three if the stem is high.

Indeed $m=3u$ for an integer $u>0$. Write $N=A(za)$, of order $2u$.
The established unit update gives $E+\beta S^2\equiv N^3$ below $8u$.
Both choices for $r$ have derivative zero. Differentiating this update
and $S^2E\equiv r$ below $15u$ gives two relations. Multiply the latter
by $\beta$ and subtract $E$ times the former to obtain

$$
  (\beta S^2-E) E' \equiv 0 \pmod{t^{15u-1}}.
$$

The error estimate uses $2k\ge15u$. As the first factor has exact
order $6u$, we get $o(E')\ge9u-1$ and then $o(S')\ge5u-1$.
The [derivative argument](../../../lean/WittCarryAtlas/High16/Derivative.lean)
uses only polynomial identities and order comparisons.

For a short window let $\bar P$ retain coefficients of $P$ at
exponents divisible by three and divide those exponents by three.
The [theorem `contracted_high_iff`](../../../lean/WittCarryAtlas/High16/Contract.lean)
gives the following necessary and sufficient tests together.

1. $k=15x$. Every nonzero coefficient of $S$ below $10x$ and of $E$
   below $18x$ has exponent divisible by three.
2. $H=\bar S^2\bar E-X^9$ vanishes below $10x$.
3. $[t^{10x}]H$ is zero or $\alpha$.

The first step ensures $S^2E-X^{27}=H^3$ through degree $30x$,
including the endpoint. In characteristic three the cube triples
each exponent and preserves its coefficient. The same boundary value
therefore selects the same high side.

This is an all-length reduction under the stated hypotheses. It does
not prove that every short or ordinary candidate fails. The
[finite prefix exclusions](../fifteen/short.md) and the converse for
a zero before the last unit remain separate.

## Verification

Nine new modules compiled with Lean 4.30.0 using the pinned Mathlib
`c5ea00351c28e24afc9f0f84379aa41082b1188f`. Verification used direct
compilation in a temporary object directory with the previous compiled
modules and the additional dependencies of `Ternary.FourBranches`.
All 38 [axiom reports](../../../lean/Audit16Boundary.lean) listed
only `propext`, `Classical.choice` and `Quot.sound`.
The equivalent Lake replay from the repository root is

```sh
cd lean
lake build WittCarryAtlas.High16.Contract
lake env lean Audit16Boundary.lean
```
