# Closed formulas from the positions

These two research theorems use the [double-zero proof](../two-perturbations/proof.md) and [the prefix theorem](proof.md). They require no numerical prefix evaluation. See [position.py](position.py). Both have even $h$ and give the shortest ending $k=h/2$ as order $4M$ with negative sign. For longer endings use $k_0=h/2+1$ and the high rule with the indicated scale $M$, weight $r$ and sign. The first readout can differ from the ordinary high rule as specified below.

## Adjacent last two zeros

Write $h=j+1$, $j=2v+1$, $u=\lfloor i/2\rfloor$, $d=v-u$ and $Q=3^v$. Call $u\not\equiv2\bmod3$ active. Otherwise put $\lambda=2$ if $u=2$ and $\lambda=5/3+3^{(u+1)/3-u}$ if $u\ge5$.

| Condition, first applicable | $M/Q$ | Sign |
|---|---:|---:|
| Odd $i$ | $4/3$ | $-$ |
| Even $i$, $d=0$, active | $4/3$ | $u+1$ |
| Even $i$, $d=0$, inactive | $\lambda$ | $-$ |
| Even $i$, $d>0$, active, $d\not\equiv1\bmod3$ | $16/9$ | $1-d$ |
| Remaining cases | $2$ | $-$ |

The weight is **five**. The first return at $k=h/2+4$ has order $411M$ and the same sign. In particular the positive cases are exactly even $i$ with either $d=0,\ u\equiv0$ or $d>0,\ 3\mid d$ and active $u$.

**Derivation.** The table is the initial term of $\alpha=g_j$ from [the one-zero windows](../two-perturbations/proof.md#1-arriving-at-the-second-zero). In the inactive adjacent case the sign follows from the negative leading term of $y_{u-1}$ for $u\ge5$ in [the original study](../README.md#5-one-additional-initial-one), and from $g_5=-s^{18}+s^{20}+O(21)$ at $u=2$. In the separated active case the even window at $j$ has coefficient $1-d$, followed in case of cancellation by the negative direct term. This distinction is why the sign can now be positive.

Write $I_a$ for (G) omitting splits at and after $j$. In units of $Q$ the costs at $j+1,j+2,j+3,j+4$ are at least $8/3,4,8,12$ respectively, with the odd rows improved to $16/3,16$ for even $i$. These are the one-zero lower bounds with the same omissions as in the odd-$j$ pair proof. Thus in units of $M$ the bounds are $4/3,8/3,4,8$. Put $a=g_{j+1}$ and $P=g_{j+2}$. The linear terms at the zeros give $a=\alpha+O(4/3)$ and $P=a+O(8/3)$. At $j+3$ the divided cubes of $a$ and $P$ combine to order at least $2+8/3$, so $U=-P^2+O(4)$. At $j+4$ both zero splits cost at least nine. The fourth powers of $P$ cancel in $-D_1(1,P)-D_0(1,U)$, leaving $Z=P^5+O(6)$. Changing the terminal at $P$ and omitting the final square instead leaves $-P^4$ first, proving the shortest case.

For the history test at $n=j+3$, the last two zeros cost at least 9 and 27 in the two comparisons, then increase relatively by three per step. The preceding $P$ has costs $L_{2l}/3^l,L_{2l+1}/3^l$, which meet the stated exception and all other bounds. For $d'<j$ the unit rows at $2a',2a'+1$ have orders at least $(2/3)3^{a'},(4/3)3^{a'}$. In the first comparison use $L_{2b+1}\ge18\cdot3^b$ on the even positions and $L_{2b}\ge9\cdot3^b$ on the odd. Both yield at least $36Q$ in the original scale after division by $3^l$. In the second the corresponding bounds give $54Q$ and $72Q$. The direct terms meet these minima. The zero at $i$ costs at least $3^{j+3-i}H(i)$ initially, with a further factor three for the second comparison. All suffice since $M\le2Q$. This proves the hypotheses for the return at five.

## Even second and third zeros outside the early case

Take $j=2v$ and $h=j+2+2l$. Exclude precisely odd $i$ with $(j-i-1)/2\equiv1\bmod3$. Use the [even-$j$ pair table](../two-perturbations/README.md#two-zero-outputs-input-20) **before** its terminal adjustments. Denote its physical scale by $N_0=m3^v$, its weight by $r_0$, and its sign by $s$. Put
$$
 l=3b+e,\quad N=3^lN_0,\quad M=2N,\quad \rho=F^b(r_0),
$$
where $F$ is the signed-weight update in the pair table (the sign stays $s$). Write $(z,c)$ for the new high weight and sign. The last column $(f,t)$ gives the first readout $(3Mf,t)$ at $k_0$.

| Phase | Condition | $(z,c)$ | $(f,t)$ |
|---|---|---|---|
| 0 | all | $(6,+)$ | $(6,-)$ |
| 1 | $b=0,\rho=5$ | $(6,-)$ | $(41/6,-)$ |
| 1 | $b=0,\rho>5$ | $(6,-)$ | $(13/2,+)$ |
| 1 | otherwise | $(6,-)$ | $(4+\rho/2,s)$ |
| 2 | $\rho<5$ | $(4+\rho/2,s)$ | $(6,+)$ |
| 2 | $b=0,\rho\ge5$ | $(13/2,-)$ | $(6,+)$ |
| 2 | otherwise | $(4+(30+3\rho)/18,-s)$ | $(6,+)$ |

All later readouts use $(z,c)$ in the high rule. The last line **reverses the old sign**. For example $(1,2,14)$ uses $\rho=137/27$ and gives $1055/162$ positive. The separate cube controls the first readout. The positive return is visible one full block later.

### Third-zero comparison

Temporarily use the old pair sequence $a=U_l$, $Y=Z_l$, with $a$ negative at weight one in units of $M$. At the new zero $h$, put $b_*=Y+a^2$ and $P=a+b_*$. These identities are exact by $D_0$. The weight of $b_*$ is at least two. Write $E_*=P_0^{27}$ if $l=1$ and zero otherwise, where $P_0=g_{j+1}$ belongs to the old sequence. With $U,Z$ now denoting the new pair, we get
$$
\begin{aligned}
J=U+P^2 &= a^3-ab_*P+E_*+O(5),\\
Z &= b_*^3+P^5-P^2J-J^2+O(7)\\
  &= b_*^3+a^4b_*-a^6-a^2E_*+O(7).
\end{aligned}
$$

For the first line compare at $h$ without the last two splits. The old terms in [the pair comparisons](../two-perturbations/proof.md#3-propagating-pairs-through-positive-units) cost at least 10 old units, except for $E_*$ at $l=1$ and a possible cost 9 at $l=0$. **At $l=0$ use $O(9/2)$ in the first line and $O(13/2)$ in the next two**, which is enough for the phase-zero coefficient. The divided term $(a^3-P^3)/3$ supplies $-ab_*P$ to these precisions. At $h+1$ omit the split at $h$ in both comparisons. The old lower expression is $b_*+a^3/3$, with the divided part irrelevant after tripling. Older costs are at least 18 old units, and the new zero costs nine new units. The sixth powers in $-D_1(1,P)-D_0(1,U)$ combine to $-9P^6$ modulo the cutoff. Expanding the remaining powers gives the display. Restoring a negative terminal at $P$ instead gives $-P^4$ first. At $n=h+2$ the history bounds before $h$ follow from the old pair estimates one step later, since the old new scale is $3M/2$ (minimum costs 9 and 18 in that scale). The new zero and $P$ meet the bounds as in the adjacent calculation.

### Phase calculation

At phase zero, $Y$ has weight greater than two. Thus $b_*$ starts as $a^2$ and $Z$ as $a^6$. For phase one, use $X,W$ of the preceding pair block. Now $a=X$, $b_*=W$ of weight $\rho/2>2$. Hence $Z$ starts as $-a^6$ and $Z-U^3=W^3+a^4 W-a^2E_*+O(7)$, with $W^3$ later than $a^4W$. In the first block with $\rho>5$, $-a^2E_*$ wins and is positive since all pair seeds with $r_0>5$ have negative $P_0$. With $\rho=5$ measure in the old block scale. Then
$$
a=-P_0^6+P_0^8+O(9),\qquad W=P_0^{15}+O(19).
$$
So $a^2W-P_0^{27}$ starts with $-2P_0^{29}$, giving $41/6$ negative after multiplication by $a^2$. Otherwise $W$ gives the table directly. All these comparisons stop before weight seven.

For phase two, $a=D$ and $b_*=-a^2+\delta$ in the old notation. The sixth powers cancel and $Z$ starts as $a^4\delta$. The old $\delta$ has weight $9\rho$ with sign $s$ for $\rho<5$ in the old block scale. In the initial block at $\rho\ge5$ the old term $-X^3P_0^{27}$ leads at 45 with negative sign, including the cancellation of the other two terms when $\rho=5$. Later, for $\rho>5$, $X^5W$ leads at $30+3\rho$ with sign $-s$. Divide these by 18 for the current scale. In particular $6<z<7$ and the [extended cutoff](proof.md#high-and-the-extended-cutoff) is essential here.

### Larger extrema

For $i=4,\ j=4+6a$ with $a\ge1$ the pair scale factor is $m=38/27$ and $r_0=6/m$. Choose $h=j+2$ and $k=h/2+1$ for $(o(R)/q,\mathrm{sign})=(152/27,-)$. Choose $h=j+4$ and $k=h/2+1$ for
$$
 (o(R)/q,\mathrm{sign})=\big((2m/3)(4+3/m),-\big)=(466/81,-).
$$
These exceed the pilot maximum $50/9$. This construction makes no universal extremality claim.
