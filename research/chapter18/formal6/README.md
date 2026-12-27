# Cycle 6 · Recovering the transfer from two earlier units

[Lean module](../../../lean/WittCarryAtlas/Binomial/Units18.lean) · [Audit](Audit.lean) · [Five terms](../nine/README.md) · [Transfer](../formal5/README.md)

Base `a6d738959f616d3bbec24ae5c1f994fda1218dee`. Lean 4.30.0.

**What is recovered?** Given the two unit-step estimates below, Lean
recovers the tie expansions and every coefficient of its obstruction
below $45D$. With the separate transfer hypotheses this determines the
exact comparison order below $27D$, its first coefficient and the test
for beating $121/5103$.

## Inputs

Work over $\mathbb F_3[t]$ with $D>0$. Write $O(q)$ for order at least
$qD$. In the intended application $T=Rca$ in normalized signs,
$X=A(R)$, $N=A(Rc)-X^2$, $A=A(T)$ and $B=B(T)$.
The four polynomial hypotheses in `Steps` are

$$
X=O(2),\qquad \operatorname{ord}N\ge\lceil14D/3\rceil,
$$
$$
A+a(X^2+N)^2=X^3+cX^4+O(9),\qquad
B=(X^2+N)^3+a(X^2+N)^4+O(18).
$$

The first estimate uses the exact identity $A=B(Rc)-aA(Rc)^2$.
These polynomial hypotheses are external inputs. The formal argument
does not require nonzero $a,c$ once the estimates are assumed.

## Output

Put $g=A+B$, $E=B-A^2$, $\ell=c-a$ and $r=\ell X^4+aNX^2$.
The tie satisfies $g=X^3+r+O(9)$ and $E=N^3+X^3r+O(15)$.
When $X$ has exact order $2D$, $g$ has order $6D$ with the same
first coefficient. The obstruction $H=E^3+g^7+g^5E$ agrees with

$$
P=N^9+(\ell+1)X^{21}+(a+1)N^3X^{15}-\ell X^{22}-aNX^{20}
$$

through degree $45D-1$. The proof groups the last two summands of
$H$ as $g^5(E+g^2)$. The factors reduce to $X^{15}-X^{12}r+O(33)$
and $N^3+X^6+O(15)$. This retains $-X^{18}r$ including its fifth term.

Assume the [cycle 5 windows](../formal5/README.md) for $g,E,U,V$.
For $S=U^{26}-V^{24}$ and any $i<27D$ the result is

$$
\operatorname{ord} S=i\iff \operatorname{ord}P=18D+i .
$$

In that case, assuming exact order $2D$ of $X$,
$[t^{18D+i}]P=-([t^{2D}]X)([t^i]S)$. For finite $J=\operatorname{ord} S$
and $d=1134D$, $5103J>121d$ holds exactly when every coefficient of
$P$ through $18D+\lfloor242D/9\rfloor$ vanishes. Silence below $45D$
gives only $J\ge27D$.

The remaining transfer hypotheses on $U,V$, the identification with the
final signed response and the computational coverage of digit histories
remain separate. No enumeration is used here.

## Replay

From `lean/` run

```sh
lake build WittCarryAtlas.Binomial.Units18
lake env lean ../research/chapter18/formal6/Audit.lean
```

The module imports `WittCarryAtlas.Binomial.Transfer18`. Within
`WittCarryAtlas.Binomial.Units18.Steps`, the theorems are `tie`,
`expansion`, `read`, `leading`, `exact_iff`, `coefficient` and
`scaled_iff`. The build passed and each declaration reported
`[propext, Classical.choice, Quot.sound]`.
