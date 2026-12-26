# Keeping the exact size of the excess

Use [the signed exchange notation](../exchange7/README.md). Assume
$W_0(u)>4r$, $W_1(u)>6r$ and $W_{j+2}\ge3W_j$. Here $O(k)$
means order at least kr. Put $a=A(u), X=A(u0), Y=B(u0)$ and
$S_b=A(u0b)=Y-bX^2$. Write $P_b=A(u0bb)$. Then $Y=X^3+O(4)$,
$P_b=O(6)$ and $[t^{6r}]P_b=-\beta-b$.
For $s=u0b$ the windows give $W_0(s)\ge9r$, $W_1(s)>18r$.
In particular these hypotheses propagate at depth $2r$.

## A cancellation in the auxiliary term

Write $R_s=C(s)-S_b^3$. The [two-shift calculation](../transfer/README.md#second-step--preserving-the-precision)
through degrees below 12r gives
$$
R_s=bX^{10}+X^{11}+O(12).
$$
This part of that calculation uses $W_2(u)>12r$, $X-a=O(2)$
and the ghost cutoff at s, independent of which sign b was used.
Expand the fifth power in characteristic three:
$$
S_b^5=-bX^{10}-X^8Y+O(12).
$$
Hence $R_s+S_b^5=X^8(X^3-Y)+O(12)=O(12)$.
Keeping the eleventh-order term is essential here.

## Transfer of both responses

Use the [repeat expansion](../transfer/README.md#first-step--the-delayed-child)
with fast sign −b at s. At that stem the delayed response is $P_b$.
The first ignored terms involving $R_s$ have order at least
$3(2r)+10r=16r$, and the first window needed for the zero shift
is above 16r. Thus
$$
F_s=S_b^4P_b+P_b^3+bS_b^5P_b-S_b^2(R_s+S_b^5)+O(16)
=S_b^4P_b+O(16).
$$

To extend the [companion comparison](../origin/README.md), write
$N=S_b, H=B(s), Z=N+H, J=B(s0)$. The repeat difference is
$bJ^2+O(16)$. The second coordinate added on the final zero is
$-bZ^6+O(16)$ by the same unit formula, since the first omitted
fourth power has order 16r. Also $J=N^3+R_s-NHZ$ and
$J-Z^3=-NHZ+O(10)$. Therefore
$$
G_s-F_s=b(J^2-Z^6)+O(16)=bN^5H+O(16)=N^7+O(16),
$$
using $H=bN^2+P_b$. Back at the parent,
$G_u=P_\beta-\beta X^6+O(8)$ and $S_b^3=-bX^6+O(9)$.
Consequently
$$
F_{u0(-\beta)}=S_{-\beta}^4 F_u+O(16),\qquad
G_{u0\beta}=S_\beta^4 G_u+O(16).
$$
Since the fourth powers have order 8r, the stated [depth law](README.md)
follows if the two parent orders are below 8r. The other coordinate
is exactly 14r by the signed exchange.

## Where the last-sign pairing fails

For either sign, $G_{u0b}-F_{u0(-b)}$ starts at **15r** with
coefficient $\alpha=[t^r]a$. Indeed
$P_b-P_{-b}=bY^2+O(8)$ and
$S_b^4=X^8-bX^6Y+O(10)$. Substituting above gives
$$
G_{u0b}-F_{u0(-b)}
=bX^8(Y^2-X^6)-bX^6Y(P_b-bX^6+P_{-b})+O(16).
$$
At 15r the first term contributes $b\alpha\beta$ by the old
companion calculation. The second contributes
$-b\alpha(\beta-b)$, giving the claim. In particular a mismatch
of the larger orders is possible only if the smaller reaches 15r.

[Direct ghost replay](jets.py) checks both polynomial transfers
strictly below 16r, both signed differences at 15r and the other
depths for every qualifying parent through length seven.
[Results](jets.txt) list length, number of parents and largest r.
