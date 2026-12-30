# Why two consecutive sign contacts coincide

[Joint theorem](README.md) · [Third pair](third.md) · [Recurrence](law.py)

This is a research argument using [C15.16](../derivative/README.md)
and the [terminal displacements](../recheck/README.md#changing-the-last-sign).
Take $D=s\,d/ds$, $o=\operatorname{ord}_s$, $l(f)=Df/f$ and
$J(I,K)=l(K)-l(I)$. A contact $(m,\eta)$ means
$J(U_v^+,U_v^-)\sim\eta s^m$, hence
$H_+-H_-\sim\eta z^{(m+2)/6}$ in $z=s^2$. A signed head specifies
both the order and the nonzero trit in $\mathbf F_3$.

## Triple rule

At a triple start $j=3,6,\ldots$ write $X=X_j$, $Y=Y_j$,
$U=DX$, $V=DY$. The derivatives entering a pair use the internal
positive sign. Put $r=B3^j$, $p=o(U)$, $o(Y)=5r+\delta$,
$u=\operatorname{lc}(U)$, $\sigma=\operatorname{lc}(Y)$ and
$F=J(U,V)\sim\rho s^t$. Initialize at three with
$$
 r=27B,\quad p=a+85B+E,\quad \delta=3B+E,\quad
 t=18B-E+m_3,
$$
where $(m_3,\eta_3)$ is the [third contact](third.md).
Set $\sigma=+1$ for $h=1$ or $3\mid h$, and $-1$ otherwise.
Set $\rho=-\sigma\eta_3$, $u=\rho$ except $u=-1$ at $h=1$.

| Stopping width | Offset $m$ | Sign $\eta$ |
|---|---:|---:|
| $j+1$ | $p-2r$ | $-u$ |
| $j+2$ or $j+3$ | $2r+t$ | $-\rho$ |

Advance three pairs by
$$
 (r,p,\delta,t)\longmapsto
 (27r,p+81r+3\delta,3\delta,23r-3\delta+t),\qquad
 (u,\rho,\sigma)\longmapsto(\sigma u,\sigma\rho,\sigma).
$$
The [derivative induction](../derivative/README.md#a-repeated-pair-calculation)
gives $3r<p\le11r/3$, $0<3\delta<r$ and $o(V)=p+2r$.
We use also
$$
 0<p-3r-\delta<t<r.                                             \tag{1}
$$
Initially $p-3r-\delta=a+B$ and (1) follows by the third formula
and the four short starts. On passage to the next triple the new
left expression is $p$, which is below the new $t$.

## Initialization of the logarithmic derivative

The heads of all $X_j$ are $-1$ by the restart and cubing. At $j=3$
the formula $Y_3=x^{20}R+[144]$ of C15.16 gives $\sigma$ for $h\ge5$,
where $R$ has the head of $Y_0^3$. The [refined derivatives](../projective3/transport.md#the-three-pairs)
give leading coefficients $-\sigma\alpha,-\alpha$ for $U_3^+,U_3^-$,
since $U_1$ has coefficient $\alpha$ and $x,z$ in that notation both
start with coefficient $-1$. The [four seeds](seeds.txt) check the
short starts including the ratio of those coefficients, $1/\sigma$
for $U_3^-/U_3^+$.

Write $Z=Y_2$ here. At $U=U_3^+$ the other sign satisfies
$U_3^-=U+ZV_2$ exactly. Hence the older contribution to $V/U$ is
$$
 K_1(1,Z)V_2/U=\frac{Z^2(1-Z^6)}{1+Z}(U_3^-/U-1).
$$
Here $Z$ has order $36B$ and head 1, and $o(V_2)\ge a+49B$
by (8) of C15.16 or the short checks. The derivative of the prefactor
has relative order at least $a+13B>m_3$. Differentiating the last
parenthesis gives head $\eta_3/\sigma$ at order $m_3-E$.
Thus this term in $D(V/U)$ starts at $72B-E+m_3$.
The immediate term $X-X^2$ in $V/U$ starts at $54B$ with derivative
of order $p>81B$. The next older kernel already costs $162B$
on $U_2^+$ before dividing by $U$ and $o(U_2^+)\ge a+31B$.
Earlier terms clear the cutoff by the run bounds. Dividing by
$V/U\sim X$ gives the asserted $t,\rho$.

## Transfer at each position

Within the triple let $r,p$ denote the **current** scale and order.
Write $S=V/U$, $C=U_{\rm next}^+/U$, $C'=U_{\rm next}^-/U$,
$F=l(S)$, $G=l(C)$ and $T=F-G$.
The exact sign change $C'=C+YS$ gives
$$
 J(U_{\rm next}^+,U_{\rm next}^-)=\frac{YS}{C'}(V/Y+T).          \tag{2}
$$
At all positions $S\sim X$ and $C=K_1(1,X)+(Y-Y^2)S+O(s^{10r})$.
The omitted term costs at least $12r+2r/3-2r-e_0>10r$
after division, with $e_0$ the previous extra, $0\le e_0<4r/9$.
This uses the [older row estimates](../contacts3/README.md#two-derivative-ratios)
with positive kernels. At the initial triple start the $Y_2$ kernel
costs $324B$ on $V_2$, giving the same margin.

**First position.** Both $C,C'$ start with $X^3$. In $DC$ the term
$VS$ costs $p+4r$, and $Y DS$ costs $7r+\delta+t$.
The derivative of $K_1(1,X)$ costs at least $6r+p$.
Thus $o(G)>t$. By (1) the term $V/Y$ leads inside (2), giving
$S V/C'\sim U/X$, of order $p-2r$ with coefficient $-u$.
The outgoing $T$ has the head of $F$.

**Moving to a new position.** Use subscript $-$ for the preceding
pair. At the remaining positions and when passing to the next start,
$p=p_-+2r+e_0$. The previous $T_-$ has order $\tau<r/3$
and $o(G_-)\ge\tau$, as checked at each step below. The ratio expansion is
$$
 S=X-X^2+L+R_0,\quad L=K_1(1,Y_-)V_-/U,\quad
 R_0=K_2(1,X_-)U_-/U+O(s^{12r-p}).
$$
Consequently $o(R_0)\ge4r-e_0$,
$o(DR_0)\ge4r-e_0+\tau$ and $DL\sim L T_-$.
Indeed the respective kernel logarithmic derivatives
$-U_-/(1+X_-)$ and $-V_-/(1+Y_-)$ cost more than $\tau$.
The bound on the older error follows by tripling the kernel exponent
at each step back, as in [C15.16](../derivative/README.md#finishing-the-induction).
For the next two positions we use
$$
 DC=(X^2+Y)U-XLU+Y DL+\text{higher terms}.                      \tag{3}
$$
This follows by expanding $S^2U+Y DS$. The discarded terms cost
at least $\min(6r+p-e_0,10r,2o(L)+p,8r-e_0+\tau)$.

**Second position.** Write $d$ for the start's $\delta$ and
$\tau=t$ for the start's $t$. Now $e_0=0$,
$Y\sim-X^2$, $X^2+Y\sim Y_-^3$ of order $5r+3d$,
$o(L)=11r/3+3d$ and $\operatorname{lc}(L)=\sigma$.
Here $p\le(2+11/9)r$, so $DS\sim U$.
We have $C\sim X Y_-^3$, $C'\sim-X^3$.
In (3) the last term leads at $23r/3+3d+\tau$.
The first costs $5r+3d+p$ and the middle costs $17r/3+3d+p$.
The discarded terms are later since $3d<r/3$ and $\tau<r/3$.
It follows that $G$ starts at $t_2=2r/3+\tau<r$ with trit $\rho$.
Both $F,V/Y$ start at $p-2r>r$. Thus $T$ and (2) both have
head $-\rho s^{t_2}$ because $YS/C'$ has head 1.

**Third position.** Now $e_0=r/3+3d$, $\tau=t_2$ and
$Y=X^2+O(s^{5r})$. Write $w_0=2r/3-e_0>0$.
Then $o(L)=2r+w_0$ with head $-\sigma$.
We have $C\sim-X^3$, $C'\sim-YL$ by cancellation of the immediate
heads, with the residual in $Y$ costing an extra $r>w_0$.
Here $DS\sim DL$, so $F$ has head $-\sigma\rho$ at
$t_3=w_0+\tau<2r/3$. In (3) only $Y DL$ contributes through
$6r+t_3$, since all other bounds exceed $7r$.
Hence $G$ has the opposite head to $F$ and $T$ has the head of $G$.
Equation (2) gives trit $-\rho$ at $t_3-w_0=t_2$. This proves the tie.

**Next start.** Here $e_0=0$, $\tau=t_3$ and $o(L)=8r/3$
with head $-1$. Again $DS\sim DL$. Thus $F$ has order
$2r/3+\tau<r$ and coefficient $\sigma\rho$. In the **original**
scale this order is $23r-3d+t$. The successive heads of $C$ were
$-1,-\sigma,+1$, giving the new $u$. The high even head cubes and
is multiplied twice by a fifth power with head $-1$ in the residual
updates, so $\sigma$ persists. The derivative increments add
$81r+3d$ at the original scale. This completes the induction.
