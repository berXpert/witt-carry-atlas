# Amplification by final-digit replacement

Base `788373d2c740f715ec620dae0a9fbbf8bcf4460b`.
Research proof with a finite seed certificate. This extends the
[observed chains](../origins/README.md) to every iteration. No Lean
verification is claimed.

Replace the last nonzero digit c of a word ending in c by the three
digits $(-c),c,(-c)$. This edits the previous word. At step k put
$s=3^k$. Each word below and its negative are ties at depth $162s$.
The smaller signed child order is twice this depth. The larger order
is m, and the gap is the order on the negative minus that on the word.

| Seed | m | m on negative | Gap |
|---|---:|---:|---:|
| 122111111 | $426s$ | $411s$ | $-15s$ |
| 122211212 | $423s$ | $432s+1$ | $9s+1$ |

Thus the normalized signed gaps are respectively $-5/54$ and
$1/18+1/(162s)$. Unlike [the zero-sign paths](../transfer/README.md),
both have nonzero limits.

## Induction hypotheses

Use the notation, rational ghost comparison, and exclusive cutoffs
$W_j$ of [16.11](../transfer/README.md). Write $O(q)$ for terms
of order at least q. Put $w=zc$, $z=vh$ with h,c signs. Set
$U=A(v)$, $X=A(z)$, $Y=B(z)$, $R(z)=\operatorname{auxC}(z)-X^3$.
Here U without an argument denotes this particular polynomial.

Assume the orders of U,X,Y are $r,2r,3r$ with $r>0$, and

$$
Y=U^3+O(4r),\qquad R(z)=Y^3+O(10r),\qquad
W_1(z)\ge18r,\quad W_3(v)\ge30r.
$$

Let $E=A(z,c,-c)$ have order $6r<m<9r$, where commas mean appending.
Then $A(z,c)=Y-cX^2$ has order $3r$. Since E is the delayed child,
the other child has order $6r$. We prove that these hypotheses recur
at $v'=z,-c$, $z'=z,-c,c$, $c'=-c$ with

$$
r'=3r,\qquad m'=\min(3m,16r+m).
$$

## The next two coordinates

Use the [unit identities](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean).
Put $P=A(v')=Y+cX^2$ of order $3r$. Then

$$
\begin{aligned}
E &=X^3+cY^2+X^2Y-cX^4+O(9r),\\
X' &= X^3-cY^2+X^2Y+cX^4+Y^3+O(10r).
\end{aligned}
$$

Indeed $B(z,c)=X^3+R(z)+cX^4+O(10r)$, and
$E=B(z,c)+c(Y-cX^2)^2$. Switching c to its negative gives the
second formula with the term $Y^3$ retained. Cancellation in E forces
$X^3+cY^2=O(7r)$, so $X'$ has order $6r$.

Now $B(v')$ has order $6r$, and $W_0(v')\ge18r$ by the cutoff
recurrence. Ghost two agrees with $\operatorname{auxC}(v')$ below
$18r$ since $\min(9\cdot3r,3\cdot6r)=18r$. Hence
$\operatorname{auxC}(v')=P^3+O(18r)$ and the same unit identity gives

$$
Y'=P^3+cP^4+P^5+O(18r).
$$

In particular its order is $9r$ and $Y'=P^3+O(12r)$ as required.
For $W_1(z')$ the three bounds are at least $54r,27\cdot2r,21\cdot3r$.
For $W_3(v')$ they are at least $90r,189r,81\cdot2r$.
Here we used $W_{j+2}\ge3W_j$ twice, once for each inherited bound.

## The extra term in ghost two

We need one more order of precision than the basic comparison.
Write $G_j$ for wordGhost and $\phi$ for substitution of $t^3$.
Let $\Delta_j(a,T)=D_{j+2}(a,T)-D_j(a,T^3)$ as in the
[tripling strip](../../../lean/WittCarryAtlas/Ternary/TriplingStrip.lean).
Use $\equiv$ below for agreement modulo $3\mathbb Z_{(3)}$ in
degrees below $30r$, with integral lifts of polynomials preserving
their orders. The three appends from v give

$$
G_2(z')-\phi G_0(z')
\equiv -\Delta_2(h,U)-\Delta_1(-c,X)-\Delta_0(c,P)
\equiv U^{27}+P^9/3.
$$

For the first equality expand wordGhost_append three times, retaining
the defects. The inherited term vanishes by $W_3(v)$. Replacing the
expansion of a lift by its cube inside $D_j$ uses carryF_congr, as
in [lift_tripling](../../../lean/WittCarryAtlas/Ternary/RowAgreement.lean).
For the second equality the scalar residues below degrees 30, 15 and
10 respectively are $-T^{27}$, zero, $-T^9/3$. The replay verifies
these directly from binomial coefficients for either sign.

On the other hand normalized ghost two is the sum of the lifts of
$\operatorname{auxC}(z')$, $(Y')^3/3$ and $(X')^9/9$, the last
term starting at $54r$. Below $30r$ the middle term agrees with $P^9/3$.
Indeed choose a lift of $Y'$ equal to the cube of the lift of P plus
terms of order at least $12r$. Cubing its difference from that cube
in the binomial expansion gives first possible change at $2\cdot9r+12r$.
Any change of lift by multiples of three disappears after cubing and
dividing by three. Thus the two denominators cancel and
$R(z')=U^{27}+O(30r)=(Y')^3+O(30r)$ using $P=Y+cX^2$ and
$Y=U^3+O(4r)$. This closes the extra precision requirement.

## Why the two laws differ

At the next step
$E'=(X')^3-c(Y')^2+(X')^2Y'+c(X')^4+O(27r)$.
Substituting the approximations for $X',Y'$ above introduces errors
of order at least $25r$. For example the error in $(X')^2Y'$ starts
at $6r+10r+9r$. It suffices to check $c=1$ since negating X,Y,c
negates all displayed approximations to P, E, X', Y', E'.

Put $Z=X^3+Y^2+X^2Y-X^4$. In weights $(2,3,8)$ for $(X,Y,Z)$,
substitute the approximations and reduce $Y^2=Z-X^3-X^2Y+X^4$.
The resulting terms through weight 24 are precisely

$$
Z^3+X^8 Z.
$$

The [symbolic replay](check.py) does this calculation in the quotient
ring. The substitution never decreases weight. We have $Z=E+O(9r)$,
so Z has order m. If $m\ge8r$, terms of weight above 24 start at
$25r>16r+m$. If $m<8r$, every variable has actual order at least
its weight times $m/8$, so these terms have order greater than $3m$.
Replacing Z by E also leaves the leading result unchanged. At equality
$m=8r$ the leading coefficients of $E^3$ and $X^8E$ coincide over
the ternary field and add to a nonzero coefficient. This proves the
stated minimum, which lies strictly between $6r'$ and $9r'$.

Below the threshold $8r$ the delayed order triples. Above it the
excess $m-8r$ stays fixed. The initial orders are 426, 411, 423
and 433 at $r=54$. Only 433 exceeds the threshold 432, by one.
This proves the two formulas in the first table.

## Replay

Run `python3 research/chapter16/amplify/check.py` from the repository
root with assertions enabled. The script checks the scalar residues,
the weight-24 polynomial identity, and all four base cases modulo
$t^{540}$, with the window bounds from the earlier seed replay.
It recovers $\operatorname{auxC}(z)$ from
$B(z0)+XY(X+Y)$. The four triples (m, $W_1(z)$, $W_3(v)$) are
(426,1134,2916), (411,1134,2916), (423,972,2916), (433,972,2916).
