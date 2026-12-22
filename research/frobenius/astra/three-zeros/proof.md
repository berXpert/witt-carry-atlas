# A classification from a finite prefix

These are mathematical arguments, pending independent review. The theorem classifies an infinite run of endings at once whenever the explicit prefix tests below pass. The tests are sufficient. The position proofs also cover inputs without relying on the numerical precision of the tests. See [position formulas](positions.md) for two classes where no prefix calculation is needed.

## Coordinates

Use the [centered equation (G)](../two-perturbations/review.md), the [scalar orders](../../../../exploration/scalar-bounds.md) and [tripling table](../../../../exploration/tripling.md). At $s=t-1$ let $g_a$ be the variation of positive coordinate $a$. In the order of reading, the changes at $i<j<h$ must be 200. The first 2 stops the carry. The output constants are negative before it, zero at the three selected positions, positive elsewhere until the negative terminal. Continue by positive units temporarily. With $F_b(c,x)=((c+x)^{3^b}-c^{3^b})/3^b$, $D_b=F_{b+1}-F_b$ we have
$$
g_a\equiv D_{a-1}(1,s)-D_{a-1}(-1,s)-\sum_{d<a}D_{a-1-d}(c_d,g_d).
$$
The sum starts at 1. Use integral lifts supported on the indicated orders and additive congruence modulo $3\mathbb Z_{(3)}$. A change by a multiple of 3 in a lift changes its $3^b$ power by a multiple of $3^{b+1}$. The divided terms must be combined before field reduction. The symbol $O(d)$ means order at least $d$, excluding the endpoint from the comparison.

Put $k_0=\lceil h/2\rceil+1$ and $n=2k_0$. Measure
$$
P=g_{n-1},\qquad U=g_n,\qquad Z=g_{n+1},\qquad
M=\min(o(U)/2,o(Z)/3).
$$
These are readouts on prefixes ending one place before each subscript. The shortest ending $k=k_0-1$ is separate. It can be computed on that prefix with the actual terminal 2. In what follows, weights are orders divided by $M$ and an advance replaces $n,M$ by $n+2,3M$.

## History test

In the comparison from $a$ to $a+2$ subtract (G) at $s^3$. An old position $d<a$ costs at least
$$
o(g_d)\begin{cases}
3^{a-d} & c_d=0,\\
L_{a-1-d} & c_d\ne0,
\end{cases}
\qquad (L_0,L_1,L_2)=(9,21,27),\quad L_{b+3}=9L_b .
$$
The direct difference costs at least $L_{a-1}$. For the fixed history $d<n$ and the direct term test the following minima at $a=n+2l$ and $a+1$, in units of $3^l M$.

| Branch | First comparison | Second comparison |
|---|---:|---:|
| Low | 7 | 12 |
| Middle | 9 | 15 |
| High | 9 at $l=0$, 11 thereafter | 21 at $l=0$, 18 thereafter |

For high at $l=1$ allow 9 at $d=n-1$. Testing $0\le l\le6$ suffices since six steps multiply unit costs by $9^4$ and the scale by $3^6$. The zero costs increase relatively faster. The implementation starts with the lower bounds from (G), using $H(2v+1)=2\cdot 3^v$, $H(2v+2)=4\cdot 3^v$ at a unit split of that length, and $3^{a-d-1}$ at a zero. It computes individual rows when necessary.

For already formed pairs with weights at least $(2,3)$ the older pairs cost at least 9 in the first comparison and 18 in the second. For weights at least $(2,4)$ the first minimum improves to 12. Indeed a pair $b\ge1$ steps back costs at least $\min(2 L_{2b-1},3 L_{2b-2})/3^b$ and $\min(2 L_{2b},3 L_{2b-1})/3^b$ respectively, with 4 replacing 3 in the numerators for the improvement. Check $b=1,2,3$ and advance by three. In the second comparison the current $U$ is also old, of cost at least 18. We handle its endpoint explicitly below.

## Low and middle

In current weights the new terms in the first comparison are $-D_1(1,U)-D_0(1,Z)$. The second comparison has corresponding inputs $Z,U'$. For the actual terminal readout change the constant at $Z$ to $-1$. This gives $A=U'-Z^2$ exactly in the field. For $B$ omit the final square and retain the divided cube $-A^3/3$, as in the [pair proof](../two-perturbations/proof.md#5-reading-out-the-changed-word). The separate subtraction $R=B-A^3$ is in the field.

* **Low.** For $3\le r=o(Z)/M<4$ write $\sigma$ for its sign. Then $U'$ has weight at least 6 and $Z'=Z^3+O(12)$. The readout $R$ agrees with that cube below 12. This remains true if $U$ has higher order or its next leading term cancels. At every $l=k-k_0\ge0$ return order $3^{l+1}Mr$ and sign $\sigma$.
* **Middle.** Suppose $U$ has weight 2, and $Z=cU^2+V$ for $c=0,\pm1$, $4<r=o(V)/M<5$, with residual sign $\sigma$. Then
$$
X=U'=U^3+U^4-Z^2+O(9),\qquad Z'=Z^3-X^2+O(15).
$$
If $c\ne0$, $X-U^3$ costs at least $4+r$, so $X^2-U^6$ costs at least $10+r>3r$. For $c=0$ no replacement is necessary. Thus $Z'-(c-1)X^2$ starts as $V^3$. At every $l$ return weight 4 with sign $c-l$ reduced in the field if nonzero, otherwise weight $r$ with sign $\sigma$. Multiply the weight by $3^{l+1}M$. The readout agrees with $Z^3$ below 15.

These proofs also give the bounds assumed on previously formed pairs by induction. In particular a weight-four lead alone does not determine the answer even when its sign is known.

## High and the extended cutoff

Suppose $U$ starts negative at two, $Z$ starts at $5\le r<7$ with sign $\sigma$. Require either $o(P)/M\ge11/9$, or $P$ has weight one and $U=-P^2+O(3)$. In the latter case retain $E=P^{27}$, otherwise set $E=0$. At $r=5$ require $P$ of weight one, $U=-P^2+O(3)$ and $o(Z-P^5)/M>17/3$.

The first step has $X=U^3+U^4+O(9)$. We need
$$
 W=Z'+X^2=Z^3+Z^4+O(21),\qquad R=Z^3-Z^4-U^9+O(21).
$$
The fourth power of $Z$ never affects the lead. Indeed the current old term $-\Delta_0(U)$ contributes $U^9/3+U^{10}$ below 21 by binomial expansion. With a compatible lift, $-X^3/3$ contributes $-U^9/3-U^{10}$ in this window. The same holds for $A$ since $A-X$ costs at least 10. This cancellation at **20** extends the pair proof. All other old terms satisfy the test. The first readout is consequently as follows, with weights measured before division by three.

| Condition | Weight of $R$ | Sign |
|---|---:|---:|
| $r<6$ | $3r$ | $\sigma$ |
| $r>6$ | 18 | $+$ |
| $r=6,\ \sigma=+$ | 18 | $-$ |
| $r=6,\ \sigma=-$ | $3o(Z-U^3)/M$ if below 21 | sign of $Z-U^3$ |

If the last test does not decide the lead, compute just this terminal word separately. No subsequent return uses this readout.

Here are details of the block, extending [the two-zero calculation](../two-perturbations/proof.md#4-the-three-step-map). Let $D=U''$, $\delta=Z''-D^2$. Keep weights in the initial scale. At the second step the history exception is exactly $E$ below 33 because the residues of $-\Delta_2(1,x)$ at degrees 27 through 32 are $1,0,0,0,0,0$. The two steps give
$$
\begin{aligned}
D&=X^3-X^2W-W^2+X^5+E+O(33),\\
\delta&=W^3+X^5W-X^3 E+X^3W^2+O(51).
\end{aligned}
$$
Indeed $Z'=-X^2+W$ and $\delta=(Z')^3+(Z')^4+D^2+O(54)$. The $X^8$ terms cancel. All products of two corrections to $X^3$ cost at least 54 and $X^6W$ costs at least 51. Thus the intermediate second weights are four, first negative then positive. Since $o(\delta)/M\ge45$, the third step gives
$$
 U'''=D^3+D^2\delta-\delta^2+O(90),\qquad
 Z'''=\delta^3+X^{15}\delta+O(144).
$$
Here $D^5-X^{15}$ costs at least 99. The image of $-X^3E$ is zero below 144 because $X=-P^6+O(8)$ when $E\ne0$. The error $O(51)$ now costs at least 141. If $r>5$, the remaining first term is $X^{20}W$ at $120+3r<141$, with sign $\sigma$. At five, $X=-P^6+P^8+O(9)$ and $W=P^{15}$ through 17. Hence $W^3+X^5 W$ starts as $5P^{47}$ and its image starts at **137 with the sign of $P$**. The quadratic term in $W$ starts at 48 and cannot change this.

Consequently a block sends
$$
 5\longmapsto137/27,\qquad r>5\longmapsto5+(r-5)/9
$$
and preserves the sign. At the next block the preceding unit has relative weight $4/3$, and all the old pairs cost at least 12 and 18 respectively. Only the strict cutoff 18 for $W$ is now available, which suffices since the new $r$ is strictly below 6. The same computations through the required lead therefore iterate. At $l=3b>0$ return the iterated weight and sign, at $3b+1,3b+2$ return weight four negative, positive respectively. Multiply by $3^{l+1}M$ as before.
