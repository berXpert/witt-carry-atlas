# Cycle 4 · All indices after the second collision

[Lean source](../../../lean/WittCarryAtlas/Binomial/Scaled18.lean) · [Axiom audit](Audit.lean) · [Earlier criterion](../formal3/README.md) · [Research family](../collision/README.md)

Base `a875d05c47a8bc3bba4d6ae5f39afe0885dc42a8`. Lean 4.30.0.

## Conditional scaled criterion

Take $k=6D$, $D>0$, and work over $\mathbb F_3[t]$. For the intended
application $x,y,z$ and $U,V$ are normalized entrance and output units
as in [cycle 3](../formal3/README.md). The assumptions are $x(0)=1$,
$\delta\ne0$ and the following windows **through $26D$ inclusive**.

$$
x\equiv z^3+\delta t^{18D}y,\qquad
U\equiv x^2y^3,\qquad V\equiv x^6\pmod{t^{26D+1}}.
$$

Suppose the second collision has occurred, so
$J=\operatorname{ord}(V^7-U^8)>24D$. Write $F=x^9-zy^8$ and set

$$
L_i=
\begin{cases}
F_{8D+i/3} & 3\mid i,\\
0 & 3\nmid i
\end{cases}
-\delta(y^{25})_{6D+i}.
$$

For every $0\le r\le 2D$, $J>24D+r$ exactly when $L_i=0$ for all
$1\le i\le r$. If $L_r$ is the first failure, the comparison has
order $24D+r$ and coefficient $L_r$ there. Thus for $d=1134D$
and finite $J$ the formal result is

$$
567J>13d \quad\Longleftrightarrow\quad
L_i=0\ \text{for every }1\le i\le2D.
$$

To see why the coefficient survives, the windows give
$V^7-U^8\equiv x^{15}(F^3-\delta t^{18D}y^{25})$ to the same precision.
The bracketed expression has coefficient $L_i$ at $24D+i$ by
Frobenius. The multiplier has constant coefficient one, preserving
the first nonzero term.

At $D=1$ the only tests are $(y^{25})_7=(y^{25})_8=0$.
At larger scales, checking just the two rescaled positions can
omit an earlier failure. After **all** indices below $2D$ pass,
the final comparison requires $(y^{25})_{8D}=0$ when $3\nmid D$,
or $F_{26D/3}=\delta(y^{25})_{8D}$ when $3\mid D$.

The Lean result supplies neither the word-to-window implication
nor a bound on the ratio across all words. The prefix test allows
infinite order. Only the numerical ratio comparison assumes finiteness.

## Replay

From `lean/` run

```sh
lake build WittCarryAtlas.Binomial.Scaled18
lake env lean ../research/chapter18/formal4/Audit.lean
```

The module imports `WittCarryAtlas.Binomial.Next18` and uses its
definitions of `F` and `E`. In `WittCarryAtlas.Binomial.Scaled18`,
`gap_eq` and `Windows.reduce` establish the reduction.
`Windows.prefix`, `Windows.first_failure` and `Windows.scaled_iff`
provide the interval, leading term and ratio tests.
`Windows.end_test` and `Windows.one` specialize them.
The build passed. Each of the seven axiom checks reported
`[propext, Classical.choice, Quot.sound]`.
