# Two resets from one ghost coefficient

Base `5dff98dfd76a6e09a81ea6461b8e4491e98dbf0f`. Research proof and finite
certificate. The argument below has not been formalized in Lean.

The [two-step test](../tree/README.md) had 18 false alarms. At each of
nine parents the same term in the second difference coordinate erases
the gap on **both** continuations. On the 122 side each parent is
$w=u0fgg$, with $f=-g$ the slow sign at u. Negate all digits for the
other side. Let a be the fast sign at w. Gaps are the delayed order on
the negated side minus that on the original side.

| u | suffix | gap at u | gap at w | delay after 0a | delay after aa |
|---|---|---:|---:|---:|---:|
| 122111111, 122111211 | 0211 | −15 | −15 | 6318 | 7290 |
| 122112211 | 0122 | −4 | −4 | 6318 | 7290 |
| 122211102, 122221102 | 0211 | 0 | 4 | 4212 | 4860 |
| 122211111, 122221111 | 0122 | 4 | 4 | 6318 | 7290 |
| 122211212, 122221212 | 0122 | 10 | 10 | 6318 | 7290 |

Each of the last two columns applies to **both sides**. The
[unpaired seed](../language/README.md) 122112211 gives the singleton
row. Its gap survives through 1221122110122 and vanishes on 01 and 11.
For the third row the gap has already returned once after vanishing.
A reset here refers only to the reported orders at that step.

## A conditional rule

Use [the transfer notation](../transfer/README.md) over $\mathbb F_3[t]$.
At a tie w write $A=A(w), B=B(w), R=C(w)-A^3$, $d=\operatorname{ord}A$,
$\operatorname{ord}B=2d$, and $E=B+aA^2$ of order $m>2d$.
Suppose $W_1(w)\ge8d$ and $\operatorname{ord}R=9d/2$. Then

$$
\begin{aligned}
A(w0aa)&=A^4E+E^3-A^2R+O(7d),\\
A(waaa)&=E^3+aA^3R+aA^5E-A^3E^2+O(8d).
\end{aligned}
$$

For $m>5d/2$ the unique lowest terms are $-A^2R$ and $aA^3R$.
Hence the delayed orders are $13d/2$ and $15d/2$. For $2d<m<5d/2$
the unique lowest terms are $A^4E$ and $E^3$, giving $4d+m$ and
$3m$. At equality the displayed terms can compete. In both strict
cases $A(w0a)$ and $A(waa)$ have orders $2d$ and $3d$. Switching
the final sign changes the response by a nonzero multiple of their
squares, giving fast orders $4d$ and $6d$ respectively.

To prove the first expansion put $H=A(w0)=A+B$ and
$J=B(w0)=A^3+R-ABH$. The [transfer comparison](../transfer/README.md)
gives $C(w0)=B^3+O(8d)$ using only $W_1(w)$ and the orders of H and J.
The [repeated unit formula](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
reduces through orders below $7d$ to

$$
C(w0)-H^2(J-H^3)-aJ^2
=B^3+A^4B-A^2R-aA^6+O(7d).
$$

Substitute $B=E-aA^2$ and use characteristic three. For the second
expansion put $X=A(wa)=aA^2+E$. The unit update gives

$$
B(wa)=A^3+aA^4+R+O(5d),\qquad
Z=A(waa)=A^3+R+A^2E-aE^2+O(5d).
$$

Since $W_0(wa)\ge8d$ and the ghost-two reduction cutoff is $9d$,
$C(wa)=X^3+O(8d)$. The next unit update gives $B(waa)=X^3+O(8d)$.
Expand $X^3-aZ^2$ and use $-2=1$ in the field.

## Certifying the missing term from three digits

Set $v=u0$ and $D=d(v)$. Suppose the depths at $v,vf,vfg,w$ are
$D,2D,4D,6D$, with $W_3(v)>27D$ and $W_4(v)\ge48D$.
The shift bound yields $W_1(w)\ge\min(48,81,54,84)D=8d$.
Apply [the three-append ghost identity](../amplify/README.md) through
degree $27D$. With $P=A(v)$, the inherited discrepancy is zero at
this precision. The last two scalar defects start no earlier than
$21\cdot2D$ and $9\cdot4D$. Thus modulo $3\mathbb Z_{(3)}$,

$$
G_2(w)-\phi G_0(w)\equiv-\Delta_2(f,P)\equiv P^{27}.
$$

Here $\Delta_2(f,T)$ has zero residues below degree 27 and residue
$-1$ there for either sign. Ghost two reduces to C below
$\min(9d,3\operatorname{ord}B)=36D$. Consequently R has order exactly
$27D=9d/2$, independently of which coefficient distinguished the two
delayed orders.

## Replay

Run `python3 research/chapter16/resets/check.py` with g++ and GMP.
The [script](check.py) checks the scalar residues with exact fractions.
Of 210 parents in the length-13 census, 13 have suffix 0211 or 0122.
Four have unequal paired depths and $2m=5d$ on each side. For the
remaining nine it recomputes both paths through length 13 with
[path.cpp](../horizon/path.cpp), checks the hypotheses, and compares
the resulting signed predictions with all 18 archived false alarms.
This is a retrospective explanation.
