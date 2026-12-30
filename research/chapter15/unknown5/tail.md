# Comparing stops from width three onwards

[Joint recovery](README.md) · [Short widths](../width5/README.md) · [Executable rule](law.py)

Use the notation and estimates of the [Cycle 4 induction](../terminal4/tail.md).
Write $I_v=U_v^+$, $D=s\,d/ds$, $l(I)=DI/I$ and $J(I,K)=l(K)-l(I)$.
A head $(m,\eta)$ means $J(I,K)\sim\eta s^m$, hence
$H_I-H_K\sim\eta z^{(m+2)/6}$. Signs on widths denote terminal digits
$1,2$ respectively. Put
$$
 G_i=J(I_i,I_{i+1}),\qquad W_i=J(I_i,U_i^-).
$$
For $v<w$ the desired series is exactly
$$
 \sum_{i=v}^{w-1}G_i+[c=2]W_w-[b=2]W_v.                       \tag{1}
$$
We must compute two sums past cancellation before using just heads.

## Signed rule

For each $j=3,6,\ldots$ take $r,p,\delta,t,u,\rho,\sigma$ at **the
start** of the [triple](../terminal4/tail.md#triple-rule). Set
$$
 A=p-2r,\qquad B'=2r+t,\qquad C=5r-3\delta+t,\qquad D'=5r+3\delta+t.
$$
The bounds there imply
$o(W_j)<A<B'<p<C<D'<7r<A_{\rm next}$.
Indeed $o(W_3)\le6B$ for $B=2\cdot3^h$ and $A>r=27B$ initially.
Subsequently $o(W_j)$ is the previous $B'$ and
$A_{\rm next}=p+27r+3\delta$.

| Earlier stop | Later stop | Head of (1) |
|---|---|---|
| $j^-$ | any | head of $-W_j$ |
| $j^+$ | $(j+1)^-$ | $(A,u)$ |
| $j^+$ | all others | $(A,-u)$ |
| $(j+1)^-$ | any | $(A,u)$ |
| $(j+1)^+$ | $(j+2)^-$ | $(D',\sigma\rho)$ |
| $(j+1)^+$ | $(j+3)^-$ | $(p,u)$ |
| $(j+1)^+$ | all others | $(B',\rho)$ |
| $(j+2)^+$ | $(j+3)^-$ | $(B',-\rho)$ |
| $(j+2)^+$ | all others | $(C,\sigma\rho)$ |
| $(j+2)^-$ | $(j+3)^-$ | $(p,u)$ |
| $(j+2)^-$ | all others | $(B',\rho)$ |

The signs on the two repeated contacts alone would leave the
negative stops at $j+2,j+3$ unresolved. At $h=1$, widths five and
six have sign depth 69. Their two positive stops separate at 129,
the two negative ones at 91.

## Positive transitions

Use $X,Y,U,V,S=V/U$ at the current position and write $P,P'$ for the
two next derivative ratios called $C,C'$ in the
[transfer calculation](../terminal4/tail.md#transfer-at-each-position).
At the first position $P\sim X^3$ and $DP\sim VS$. Indeed $p+4r$
is below $7r+\delta+t$ by the invariant $p-3r-\delta<t$, and the
kernel and older errors cost more. Thus $l(P)$ starts like $U/X$.
At the second and third positions use the heads of $G$ already
computed there, converting their scales $3r,9r$ to $r$. This yields
$$
 (G_j,G_{j+1},G_{j+2})\ \leadsto\
 ((A,-u),(B',\rho),(C,\sigma\rho)).
$$
The sign heads at $j+1,j+2,j+3$ are $(A,-u),(B',-\rho),(B',-\rho)$.
At $j$ the two terms at $A$ add to $(A,u)$ in characteristic three.
At $j+1$ two choices of later stop cancel the term at $B'$.

## One step to a negative stop

At position $j+1$ use scale $R=3r$ and $o(U)=p+6r$. Then
$$
 P'=K_1(1,X)-(Y+Y^2)S+O(s^{10R})\sim-X^3.
$$
Through order $23R/3+3\delta+t$ we have $DP'=-DP$.
Indeed $P+P'=2K_1(1,X)-2Y^2S+O(s^{10R})$. The kernel derivative
costs at least $6R+o(U)$ and $Y^2S$ costs $10R$.
The term $Y\,DL$ of equation (3) there leads in $DP$ at exactly
that cutoff, with coefficient $-\sigma\rho$ since
$Y\sim-X^2$, $\operatorname{lc}(L)=\sigma$ and $DL\sim L\rho s^t$.
Dividing $DP'$ by $P'$ of order $6R$ and head 1 gives
$(D',\sigma\rho)$ for $J(I_{j+1},U_{j+2}^-)$.

## Two steps to a negative stop

Write $x,y,N,V_1$ for $X,Y,U,V$ at $j+1$ and $Z,Y_2,M$ for $X,Y,U$
at $j+2$. Take $R=9r$, $e_0=R/3+3\delta$ and $w_0=R/3-3\delta$.
At this third position $Y_2=Z^2+O(s^{5R})$ and
$$
 S=Z-Z^2+L+R_0,\quad L=K_1(1,y)V_1/M,\quad
 o(L)=2R+w_0,\quad o(R_0)\ge4R-e_0.
$$
Consequently
$$
 U_{j+3}^-/M=K_1(1,Z)-(Y_2+Y_2^2)S+O(s^{10R})
             =-Y_2 L+O(s^{7R}).
$$
Here $Z^3$ cancels $Z^2Z$. The margin over the head is at least
$R-w_0>p$. The [pair update](../derivative/README.md#a-repeated-pair-calculation)
gives $Z=x^3+O(s^{24r})$ with $o(x)=6r$, and
$K_1(1,y)=y^3(1+O(s^{12r}))$. Thus through **relative** order $p$,
$$
 U_{j+3}^-/N=-x^6 y^3(V_1/N)(1+O(s^{p+1})).
$$
At $j+1$, the corresponding $S=V_1/N$ agrees with $x$ to that
relative precision. The corrections $-x^2,L,R_0$ have margins
$6r,5r+3\delta,\ge6r$. Cubes disappear from logarithmic derivatives,
and $D$ preserves the error bound. What remains is $l(x)=N/x$
of order $p$ with coefficient $u$, since $N$ has head $-u$ and
$x$ has head $-1$. This gives the second exceptional contact.

Subtract the one-step comparison from the two-step comparison.
Since $p<D'$, the result for $J(U_{j+2}^-,U_{j+3}^-)$ has head
$(p,u)$. All other entries follow from (1) by the strict bounds above.
This proves the table for arbitrary later widths, including those in
other triples.
