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

## The boundary has only two possible depths

Here $Z=r0$ with $(d(r),e(r))=(144,192)$.
Set $R=A(r), Y=B(r), X=R+Y$. By the
[same terminal formulas](../six/README.md#reduce-the-terminal-precision)
and $e(Z)\ge432$,
$$
A(Zab)=Y^3+(a-b)R^3X\pmod{t^{720}}.
$$
Indeed the mixed term in $T^2$ starts no earlier than $288+432$,
$X^5$ has order 720, and $X^4-R^3X=Y^3X$ also has order 720.
If $a=b$ the depth is 576. If $a=-b$ the
[short screen](early.cpp) tests $Y^3-aR^3X$ through degree 675.
At first discrepancy $576+k$ request $R$ through $144+k$ and
$Y$ through $\max(192+\lfloor k/3\rfloor,144+k)$.
This covers $X$ and both cubes. Silence through $k=99$ aborts.
The [output](early.txt) gives only 576 and 608, excluding 756.

This calculation uses $K=243$ and the
[prior precision traversal](../depth/README.md#why-the-search-covers-all-lengths)
on zero edges from the exact pair $(144,192)$, with 680 stored
records covering all lengths. It supersedes a slower attempt through
degree 484 which was stopped before completion. Reproduce with
C++17 and Python 3.9+ from this directory.

~~~sh
ulimit -s 65520
python3 -B early.py | diff -u early.txt -
~~~

## One predecessor class for the exceptional zero and the rise

Both require a prefix $v$ of orders $(288,288)$, followed by a zero.
For the [first exception](../minimum/README.md#safety-through-second-order-863)
at $p=96$ we need $d(v0)\ge432$. For the safe rise we need
$d(v0)=378$. In both cases $v$ itself is safe, and
[descent](../../../lean/WittCarryAtlas/Ternary/FirstException.lean)
forces $v=u i$ with $u$ a unit-ending tie of orders $(96,192)$.
The graph screen lists every possible vertex immediately before
$u$, using zero-based indices. They are 917, 943 and 945.

The last two have orders $(64,96)$. On the relevant unit edges
to $u$, [the test](unit.cpp) computes both unit successors through
288. For a successor of depth $y$ clipped at 289, request
$A(u)$ through $\min(y,288)-96$ and $B(u)$ through $\min(y,288)$,
sufficient for $B(u)-iA(u)^2$. Pull these requests back through
the preceding unit as in the boundary traversal. Here $K=288$
is below $H(11)=486$. [968 records](unit.txt) give maximum
depth 285, excluding both vertices.

Vertex 917 has only zero entrances. On this vertex only equal
successive units give overflow of the first order. Thus both
questions reduce to $v=r0ii$ with $d(r)=48$, $e(r)\ge96$ and
$r0$ at vertex 917. Replay with the same stack setting using
`python3 -B unit.py | diff -u unit.txt -` and the graph screen above.

**Cycle 9 update.** The [split traversal](../source9/precision.md)
closes vertex 917. All observed rises are at most 375. Thus
neither the exceptional zero nor the rise to 378 occurs here.
The unit survivors above remain a separate problem.

### Optional full traversal

[check.py](check.py) runs [calc.cpp](calc.cpp) with $K=431$,
still below $H(11)$. It starts at the tie edges above and
uses the same requests for $y\ne288$. For $y=288$ the unit
formula from the unit reduction gives
$B(v)=A(u)^3+iA(u)^4$ through 431. Test $A(v)+B(v)$ through
its first nonzero term, aborting if none occurs. This first
degree is the new request cutoff at $B(u)$, reduced by 96 at
$A(u)$ as before. This covers the cube and fourth power too.

At depth 378 increase the cutoff to 394. Write $X=A(v0)$,
$Y=B(v)$. By equal_zero, $e(v0)\ge864$. Thus for final unit
$c$, $A(v0c)=-cX^2$ through 772. By shift_aux at 880
($Q(v)=288$ and $1760<2592$) and the unit update,
$B(v0c)=Y^3$ through 880. Check $Y^{21}-\lambda X^{16}$
for both signs through relative degree 16. This covers both
last units. The checker aborts on silence or a traversal guard.
The manual command is `python3 -B check.py` with the stack
setting above.

**Incomplete.** The full run aborted after 362 seconds with no
terminal witness or assertion diagnostic. The inherited path and
storage guards (500 digits and estimated 2.3 GB) both abort silently.
No conclusion uses the incomplete run. The vertex 917 cases and
the unit survivors above remain open. Thus the minimum interval
$756\le d\le1134$ is unchanged.
