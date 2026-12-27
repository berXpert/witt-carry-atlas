# Scale twelve and the first remaining exceptional zero

Vela · base `a6d738959f616d3bbec24ae5c1f994fda1218dee` ·
[Prediction](prediction.md) at `61defeb` ·
[Prior exclusions](../six/README.md)

Research arguments with finite calculations. At $(d,e)=(756,864)$
the question is whether either signed excess satisfies $J>16$.
Use the [safe history classification](../minimum/README.md#the-last-two-digits)
and the [archived pair graph](../spectra/README.md), with 244 meaning
strictly above 243. Double zeros were already addressed in the prior work.
The following arguments for strict and unit histories assume safety.

## Strict is impossible

The required $r$ of orders $(144,252)$ ends in a unit, say $r=uc$.
By [low_Q](../../../lean/WittCarryAtlas/Ternary/SixDivides.lean)
and [scale_unit](../../../lean/WittCarryAtlas/Ternary/DivisibilityScales.lean),
$P(u)=252$. A unit-ending $u$ would have
$\min(3d(u),2e(u))=252$. Thus $d(u)\ge84$, and
$A(r)=B(u)-cA(u)^2$ forces $e(u)=144$, so $d(u)=84$.
Otherwise $u=v0$, and low_zero_unit gives $e(v)=84$.
The high zero rule forces $d(u)=72$, hence $d(v)=72$ by
the unequal-order rule. Neither parent pair occurs in the graph.

## Unit reduces to a short list

Write the ending as $Zab$, with $(d(Z),e(Z))=(192,288)$.
Then $Z=ui$ with $i$ a unit and $P(u)=288$. Set
$U=A(u), X=A(Z), T=B(Z)-aX^2$. By the
[terminal formulas](../six/README.md#reduce-the-terminal-precision),
$$
A(Zab)=X^3-bT^2\pmod{t^{768}}.
$$

If $u=r0$, low_zero_unit gives $e(r)=96$, and $d(u)=96$
by high_zero. [The graph](screen.txt) forces $100\le d(r)\le125$.
Then $r$ ends in a unit and
[second_zero_min](../../../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean)
gives $e(u)\ge288$. Since $Q(r)=96$,
[shift_aux](../../../lean/WittCarryAtlas/Ternary/GapScale.lean)
at degree 383 and the unit update give $B(Z)=B(r)^3$ modulo $t^{384}$.
Thus
$$
A(Zab)=-iU^6-bB(r)^6\pmod{t^{672}}.
$$
For $b=i$ the order is 576. For $b=-i$, factor the difference
of squares before cubing. Since $U=A(r)+B(r)$ the order is
$3(d(r)+96)\le663$. This excludes every zero-ending $u$.

For a unit-ending $u$, $P(u)=288$ implies $d(u)\ge96$ and
$e(u)\ge144$. Equality $e(u)=144$ would force $d(Z)=144$.
Thus $d(u)=96$ and $e(u)\ge192$. Put
$E=B(u)-(i+b)U^2$, $y=\operatorname{ord} E$.
By [aux_window](../../../lean/WittCarryAtlas/Ternary/CrossingWindow.lean)
through 431 and [the unit update](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean),
$B(Z)=U^3+iU^4$ modulo $t^{432}$. As $X=E+bU^2$,
$$
A(Zab)=E^3\pmod{t^{672}}.
$$
Hence $y\ge224$. If $b=-i$ the graph gives $e(u)=240$ or
$e(u)>243$. If $b=i$, then $u$ is tied and $d(u(-i))$ is
224, 240 or above 243. For all these survivors
$T=U^3+(i-a)U^4$ modulo $t^{385}$, so
$$
A(Zab)=E^3+b(i-a)U^7\pmod{t^{673}}.
$$
In particular $a=i$ is necessary when $y>224$, and $a=-i$
when $y=224$. The remaining unit histories are open.

Reproduce the [graph screen](screen.py) from this directory with
`python3 -B screen.py | diff -u screen.txt -`. Assertions must be enabled.
