# The missing cube comparisons after a zero

Base `989e6e81a5ae2cd9725d83bb7351f58f3a6a82b0`. Written research
proof using the [row comparisons](../transfer/README.md). This resolves
[the second descending-pair target](../../../exploration/descending.md#what-the-graph-adds-and-what-remains)
for every unit-ending tie before a first exceptional zero under the
[growth argument](../../../exploration/growth.md). The following explicit
window criterion also applies independently of that argument.

## Result

Take a ternary stem s with $d(s)=m$, $e(s)=2m$ and put $z=s0$.
Use $A,B,C,D,E,H,I$ for the seven difference coordinates at any word.
Let $W_j$ be the exclusive [row windows](../transfer/README.md).
Assume componentwise
$$
(W_0,W_1,W_2,W_3,W_4,W_5)(s)>(4,6,9,21,27,54)m.
$$
It suffices to have the corresponding row agreements to these
precisions. Put $x=A(z)$, of order m. At **either** repeated unit
$w=zbb$, $b=\pm1$, the following leading terms hold. Each displayed
power specifies only the first nonzero term.

| Quantity at w | Leading model | Order |
|---|---|---:|
| B | $-b x^6$ | $6m$ |
| $C-A^3$ | $x^{21}$ | $21m$ |
| $D-B^3$ | $x^{27}$ | $27m$ |
| $E-C^3$ | $-b x^{54}$ | $54m$ |

Thus the first three discrepancy orders are $7e/2,9e/2,9e$ for
$e=e(w)$. If $d(w)>e$, the [zero prediction with sign](../../../lean/WittCarryAtlas/Ternary/ZeroPrediction.lean)
holds exactly when $d(w)<9m$. Indeed $A(w)^3$ starts above $d(w)+2e$,
so $C(w)$ vanishes through that threshold exactly when $21m>d(w)+12m$.

## Proof of the input comparisons

Write $O(>k)$ for order strictly greater than $km$.
Use normalized ghosts $G_i$, with $\phi$ substituting $t^3$.
Ghost comparisons are modulo $3\mathbb Z_{(3)}$ on the indicated
degrees. We drop divided powers only when their full support begins
beyond the comparison. Use lifts preserving orders.

At s write $a=A(s), f=B(s)$. Ghost two gives $C(s)=a^3+O(>4)$.
The [zero formula](../../../lean/WittCarryAtlas/Ternary/Difference.lean)
gives $x=a+f$ and $j=B(z)=C(s)-afx$ of order $3m$.
Write $u=C(z), v=D(z), L=E(z)$.

On appending zero, $G_i(z)$ agrees with $G_{i+1}(s)$ below $3^i m$
for $i\ge1$, since the subtracted scalar starts there. Apply this
twice at different indices:

* Through degree $6m$, $G_2(z)$ agrees with $G_3(s)$ and thus with
  $\phi G_1(s)$ by $W_1(s)$. The first divided terms on the two sides
  start at $9m$. Hence $u=f^3+O(>6)$ has order $6m$.
* Through degree $9m$, $G_3(z)$ agrees with $G_4(s)$ and thus with
  $\phi G_2(s)$ by $W_2(s)$. The divided terms start at least at
  $18m$. Thus $v=C(s)^3+O(>9)=j^3+O(>9)$ since $j-C(s)$ has order
  $4m$. In particular v has order $9m$.

This second step avoids losing the boundary term when the window
$W_1(z)$ itself ends at $9m$. For the next three steps use
$W_j(z)\ge\min(W_{j+1}(s),3^{j+1}m)$ for $j=2,3,4$.
Comparing $G_{j+2}(z)$ with $\phi G_j(z)$ gives successively

| j | Comparison obtained | Earliest possible divided term on either side |
|---:|---|---:|
| 2 | $L=u^3+O(>21)$ | $27m$ |
| 3 | $H(z)=v^3+O(>27)$ | $54m$ |
| 4 | $I(z)=L^3+O(>54)$ | $81m$ |

The right column follows by substituting the already established
orders into $G_i=\sum_{k=0}^i r_k^{3^{i-k}}/3^{i-k}$ with
$r=(x,j,u,v,L,H,I)$. In particular L, H, I have orders
$18m,27m,54m$.

Now apply the [two-sign identities](../../../exploration/block_identity.py)
with the weights just proved. Through their respective target degrees
the three discrepancies are
$$
L-u^3+x^{12}(j^3-v+x^9),\qquad
H(z)-v^3+x^{27},\qquad I(z)-L^3-bx^{54}.
$$
Substitution proves the table. See also the
[fifth-coordinate derivation](../../../exploration/fifth-coordinate.md).

## Scope and replay

At a unit-ending tie the [simultaneous growth induction](../../../exploration/growth.md#simultaneous-induction)
uses $P=3m,Q=2m$. Its six row bounds before a first exceptional zero
are $(4.5,9,13.5,27,40.5,81)m$, strictly sufficient. Alternatively
the [odd zero-free bounds](../states/README.md) already give
$(4.5,9,13.5)m$ for the first three windows, and $W_{j+2}\ge3W_j$
supplies the rest. No zero-rise assumption is needed on those stems.

The [replay](check.py) checks the explicit windows on **9,122**
unit-ending ties through length nine from the depth census alone.
[Counts](results.txt) are per stem length. From the repository root,
run `python3 research/chapter16/revisit/check.py /tmp` with atlas1
through atlas9 in /tmp. Run `python3 exploration/block_identity.py`
with SymPy to check the weighted polynomial identities.

This does not classify every descending word or prove the remaining
$9m$ bound. It supplies the previously conditional input comparisons
on the stated domain.
