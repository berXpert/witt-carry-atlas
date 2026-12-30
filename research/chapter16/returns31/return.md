# Inserting a pair preserves a strict ordinary delay bound

[Cycle 31 trace](README.md) · [Weighted polynomial check](identity.py)

Work before a first exceptional zero, with the
[ordinary notation](../resonance30/README.md). At $z$ put $m=d(z)$,
$M=A(z)$, $H=B(z)$, $\tau=[t^{2m}]H$, $U=H/M^2-\tau$.
Use $O(r)$ for order at least $rm$, always in the scale of the
old prefix. Let $a$ be a sign.

| Operation | Conditions on $z$ | $c=\tau-a$ |
|---|---|---|
| Start | At least two terminal units, $e(z)\ge5m/2$ | $-a$ |
| Continue | At least four terminal units, $e(z)=2m$, $\tau=-a$ and $o(U)=m/3$ | $a$ |

Compare the two ties
$$
 s=z\,a\,(-c),\qquad s'=z\,a\,c\,(-c)\,c .
$$
The delayed signs are $c$ and $-c$ respectively. Indeed the two
options at $za$ give ties of depth $3m$ with trigger $c$.
The fast sign at the intermediate tie $zac$ is $-c$, giving
depth $9m$ and trigger $-c$ at $s'$.
Write $d_0=o(A(sc))-6m$ and $d_1=o(A(s'(-c)))-18m$.
Then
$$
 \boxed{d_1=\begin{cases}
 3d_0 & d_0<2m,\\
 4m+d_0 & 2m\le d_0<3m\text{ and } z\text{ has at least three terminal units}.
 \end{cases}}
$$
Thus a delay strictly below $9m$ stays strictly below $27m$ in
these cases. In the second row **the integer excess over the
eightfold cutoff stays fixed**. This includes the endpoint $d_0=2m$.

The intermediate tie $zac$ has normalized excess of order $m$
by the lone mixed term at weight seven at the start, or by the
lone cube there when continuing. Thus it always satisfies the
continuation condition with sign $-c$. The result iterates
without a length bound. Failure of highness by a wrong sign
exactly at the threshold would not give the strict delay bound.

## A further term of the second response

Put $N=H-aM^2$ and $R=(C(z)-M^3)/M^3=O(3/2)$.
For continuation $R=O(3)$ by the
[auxiliary comparison](../converse29/ordinary.md).
For $S=A(zac)$ we use the existing expansion
$$
 S=M^3(1+L),\qquad
 L=M(a-c(c+U)^2)+M^2+R+O(3).
$$
For $B(zac)$ the ordinary expansion to $O(9)$ suffices in the
first row of the boxed formula. For the second row we need
$$
 B(zac)=N^3+cN^4+M^9+O(10).
 \tag{1}
$$

Write $z=viq$, $f=vi$ for units $i,q$, with $v$ ending in a unit.
The auxiliary comparison gives $d(v)=m/3$, $e(v)\ge2m/3$,
$d(f)\ge2m/3$ and $M=A(v)^3+O(4/3)$.
In the [shift formula](../transfer/README.md#second-step--preserving-the-precision)
the starting discrepancy $G_5(v)-\phi G_3(v)$ vanishes below
$18Q(v)=12m$ by the [higher row bound](../highroot/README.md#why-there-are-only-two-windows).
The next two scalar corrections are $\Delta_2(i,A(v))$ and
$\Delta_1(q,A(f))$. The latter starts at least at $21d(f)$.
The former is $-A(v)^{27}$ below $36d(v)$.
Subtracting both and then the last correction gives, modulo
negligible rational coefficients,
$$
 G_2(za)-\phi G_0(za)
 \equiv M^9-\Delta_0(a,M)\pmod {O(10)}.
$$
Choose compatible integral lifts as in the shift formula.
We have $\Delta_0(a,M)\equiv-M^9/3$ below weight ten.
On the left the divided term $B(za)^3/3$ agrees with $M^9/3$
there, since $B(za)=M^3+O(4)$. The other divided term starts
at eighteen. Cancel the fractions before reduction, obtaining
$C(za)=N^3+M^9+O(10)$. The
[unit formula](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
gives (1). The scalar checks use exact binomial differences for
sign one. Changing sign only negates even terms.

## Comparing the two delayed children

Set $D=A(sc)/M^6$, $D'=A(s'(-c))/S^6$ and
$V=B(zac)/S^2-c$. Define
$$
 \begin{aligned}
 l&=M(a-b(c+U)^2)+M^2+R,\\
 P(M,U,a,b,c,R)&=U^3+c(l-l^2)+bM^2(c+U)^4 .
 \end{aligned}
$$
Use the [ordinary equation](../resonance30/local.md) twice.
In the old scale it gives
$$
 D=P(M,U,a,-c,c,R)+O(3),\qquad
 D'=P(S,V,-c,c,-c,0)+O(9).
$$
The second prefix ends in at least four units. Equation (1) gives
$$
 V=((c+U)^3+cM^2(c+U)^4+M^3)(1+L-L^3)-c+O(4)
$$
by expanding $(1+L)^{-2}$. For two terminal units drop $M^3$
and use $O(3)$. An error $O(k)$ here enters $D'$ only at
$\min(3k,3+k)$ or later, by the cube and the factor $S$.
In $S$ itself keep the unknown $O(3)$ in $L$ as a variable.

Expanding the displayed polynomials gives
$$
 D'=D^3+\begin{cases}
 M^4(1+aU)D &\text{start},\\
 -M^3(M+U^3)D &\text{continue}
 \end{cases}
 \quad +O(6).
$$
For $D=O(2)$ and at least three terminal units the remainder
improves to $O(7)$. To reproduce the simplification in this case,
in the start row substitute $R=MU+aU^3+O(2)$.
In the continuation row use $M=U^3-aU^4-U^5+O(2)$.
Both follow by setting $P=O(2)$ and retaining weights below two.
[The expansion](identity.py) verifies all coefficients below the
specified cutoffs for both signs, treating each unknown tail as a
separate variable. Weights of $M,U,R$ are bounded below by
$1,1/2,3/2$ at the start. For continuation use $1,1/3$ and absorb
$R=O(3)$ into the unknown tail of $L$.

For $d_0<2m$ the cube leads alone. For $2m\le d_0<3m$
the linear multiplier has leading term $M^4$ in both rows,
since $U^3=M+O(4/3)$ in the continuation row.
At equality $d_0=2m$ the cube and linear terms have identical
nonzero leading coefficient over the ternary field, so their sum
is nonzero. Above equality the linear term leads alone.
This proves the formula.
