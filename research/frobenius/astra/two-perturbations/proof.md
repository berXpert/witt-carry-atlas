# Proof of the double-zero classification

Read [the classification](README.md) for notation and [the review](review.md) for the centered equation (G), its one-zero windows and the other three replacement pairs. All signs are in $\mathbb F_3$. The notation $O(d)$ excludes degree $d$. In weighted calculations an error of weight $d$ means order at least $d$ times the stated scale. The scalar inputs are [05.2](../../../../exploration/scalar-bounds.md) and [06.1](../../../../exploration/tripling.md).

For input changes `20`, the positive output constants before the terminal readouts are $-1$ up to $i-1$, zero at $i,j$, $+1$ on the intervening and following ones, and $-1$ on the terminal 2. All variations $g_a$ depend only on the constants **before** $a$. We may continue with positive units temporarily and restore the last minus sign at readout.

## 1. Arriving at the second zero

Let $I_n$ be the right side of (G) retaining only splits at positions $a<j$. Use $a=g_j$ and $b=g_{j+1}-a$. In particular the omitted zero split at $j$ gives
$$
b=g_{j+1}-a,\qquad I_{j+1}\equiv \tilde b+\tilde a^3/3.
$$
Put $P=g_{j+1}=a+b$, $p=3^v$. The following details give the prefix data without any assumptions on higher cancellations.

### Odd first position

Set $d=j-i-1$. At $i+1$ the order is $H(i)$ with sign $-1$. For $d>0$ the one-zero windows give $a$ at weight $H(i)H(d)$, with coefficient $-1$ for odd $d$, or $1-d/2$ for even $d$. In the latter case a cancellation raises the order to at least $7/6$ of that weight, since all terms before and at $i$ cost at least $3/2$ of it.

* For odd $j$ this gives $o(a)=4p/3$.
* For even $j$ and $d>0$ the weight is $8p/9$. The next row with the split at $j$ omitted has odd length $d+1$, hence $b$ starts at $4p/3$ with sign $-1$. The divided cube is later.
* For $d=0$ the word up to $i$ is precisely the original exceptional-family construction, so $a$ starts at $2p/3$ and $b$ at $2p$, both negative, by [the fixed-point orders](../README.md). Here $a$ is the readout *after* input position $i$.

### Even first position

Write $i=2u$ and $S=g_{i+1}$. In the nonvanishing case $S$ has order $4\cdot3^u/3$ and coefficient $u+1$. For $v>u$ put $T=S^{3^{v-u-1}}$. The odd-length one-zero window gives
$$
g_{2v}=-T^2+O(32p/27).
$$
At $2v+1$ the even-length window through $2p$ gives
$$
g_{2v+1}=(1-l)T^4-s^{2p}\quad\text{through }2p
$$
if the constant at $2v$ is a positive unit. With the split at $2v$ omitted replace $1-l$ by $2-l$. Indeed all the pre-zero proper splits at this odd index have cost at least $8p/3$. Hence for even $j$ and $M=8p/9$,
$$
a=-T^2+O(4M/3),\qquad
b=\beta a^2-s^{2p}\quad\text{through }2p=9M/4. \tag{1}
$$
The square replacement costs at least $7M/3$. For odd $j$ this also proves the claimed input orders by taking $a=g_{2v+1}$, or $a=S$ at $v=u$.

In the vanishing case $u\equiv2\pmod3$, the original all-ones coordinate at $i$ is $y_{u-1}$. The [three-step lemma and its odd-prefix consequence](../README.md) give order $\lambda 3^u$ for $u\ge5$. The additional terms at $i+1$ begin at $2\cdot3^u$. At $u=2$, $g_4$ begins at 20 with positive sign and $S=-s^{18}+s^{20}+O(21)$ by (G) ([intermediate.py](intermediate.py) checks these two short rows). Thus $o(S)=\lambda 3^u$ in both cases.

For $v>u$, induction in (G) gives
$$
o(g_{2v})\ge (2\lambda/3)p,\qquad
g_{2v+1}=-s^{2p}+\text{higher terms}.
$$
Here the second formula also holds for $I_{2v+1}$ with split $2v$ omitted. To see the bounds, a post-zero odd split into an even index costs at least $2\lambda p/3$, and an even split costs at least $(4/3)(2\lambda p/3)$. Into an odd index both kinds of post-zero splits cost at least $4\lambda p/3>2p$. At the zero itself use $3^{n-i-1}o(g_i)$, and before the zero use the original $H$ bounds. For $\lambda<2$ only the split at $i+1$ reaches the even lower bound, with negative sign.

For $u=2$ the even boundary coefficient is $1+u-l=3-l$. There are $u$ odd positions before the zero with negative constants and $l$ after with positive constants. If it cancels, the first term is $-s^{38p/27}$. Indeed, through $38p/27$ the sole correction is from squaring $S$ at position 5. The other odd positions have their monomial approximation strictly below $4H/3$ (after 5 the odd split bounds just proved improve to $8p/3$). Even splits cost at least $16p/9$, and the zero split costs at least $20p/9$ at $v=3$ and relatively more later. The direct term has no correction this early. This proves the two special scales for $u=2$.

### Odd second position

Here $v<k$. Write $D=o(a)\le2p$. Then $P$ has the same initial term since $I_{j+1}$ has order at least $8p/3$ and the divided cube is later. For $L\ge1$ take weight $D H(L)$ at $j+1+L$. The old terms $I_n$ obey the one-zero bounds even with the late splits omitted. In even rows $n=2w$ they cost at least $(8/9)3^w$, and in odd rows $2w+1$ at least $(4/3)3^w$ for odd $i$ or $(16/9)3^w$ for even $i$. These are obtained from $H(i)H(n-i-1)$ and the earlier direct bound. Thus they meet the weight in the even rows and strictly exceed it in the odd rows (use $D=4p/3$ for odd $i$). The split at $j$ costs at least $3^L D$. The remaining unit induction works unchanged.

At $B$ the final length is odd, $L=2(k-v)+1$. Only the initial split at $j+1$ contributes, giving sign $-1$ at $2D\cdot3^{k-v}$. Both cubes are later since the preceding even weight is $4D\cdot3^{k-v-1}$. This proves the odd-$j$ table.

## 2. Initial pair for even $j$

We use $M=mp$ from the classification. In the early-return case of odd $i$ and cancelled even separation use the lower bound $M=28p/27$ instead. Write $n_b=o(b)$. In all cases $o(a)\ge M$, $n_b>4M/3$ **except** in that early-return case, where $n_b=4p/3=9M/7$. Thus $o(P)\ge M$, with equality outside the early return.

For positive units after $j$ put
$$
J=U+P^2,\quad U=g_{j+2},\quad Z=g_{j+3}.
$$
The following identities hold at the indicated precisions:
$$
\begin{aligned}
J&=a^3-abP+O(C) &&(j>i+1),\\
J&=O(5M) &&(j=i+1),\\
Z&=b^3+P^5-P^2J-J^2+O(\min(7M,K)).
\end{aligned} \tag{2}
$$

Take $C=4p$, improved to $6p$ for $i=4$. Take $K=6p$ for odd $i$ and $8p$ for even $i$.

* For nonadjacent positions compare $I_{j+2}$ with $I_j(s^3)$ using scalar tripling. The split at $j-1$ costs at least $9(4p/9)=4p$ if a unit, and the zero at $i$ costs $3^{j-i}o(g_i)\ge4p$. For earlier units use $o(g_{2w})\ge(8/9)3^w$, $o(g_{2w+1})\ge(4/3)3^w$ except the immediate follower of an odd zero, where the even bound is $(2/3)3^w$. The latter at $j-2$ costs at least $21(2p/9)>4p$. More remote splits meet the bound using $L_{2h}\ge9\cdot3^h$, $L_{2h+1}\ge18\cdot3^h$. The direct difference costs at least $6p$. For $i=4$ the stronger bounds $2\cdot3^w$ at odd indices and $(4/3)3^w$ at even indices hold, and $9o(g_4)\ge 6p$ when $j=6$ with the relative bound increasing for larger $j$. For adjacent positions $I_{j+2}$ itself costs at least $6M$ by the original bounds before $i$ and the zero monomial there. The two divided cubes combine as $(a^3-P^3)/3$. In this expression the additional $-b^3/3$ is negligible to the precision used for $J$ (for the early return $3n_b=4p$). This proves the first two lines within their cutoffs.
* For $I_{j+3}$ compare with $I_{j+1}(s^3)$. The direct difference costs at least $9p$, the previous zero at least $12p$ when nonadjacent, and the old units at least $6p$ using the same estimates. For clarity, a unit at $j-2$ costs at least $27(2p/9)=6p$, or $8p$ with the ordinary even bound. At $j-1$ it costs at least $21(4p/9)$. For more remote positions use $L_{2h}\ge9\cdot3^h$, $L_{2h+1}\ge18\cdot3^h$ as above. Thus even $i$ gives at least $8p$. In the adjacent case the first zero costs $9o(g_i)=6p$. The divided term in $I_{j+1}(s^3)$ costs at least $9M$, so only $b^3$ is used.
* At $j+3$ the zero monomial at $j$ starts at $9M$. The terms from $-D_1(1,P)$ through weight six are $P^4+P^5-28P^6/3$. The last split supplies $-U^2-U^3/3$. Since $J$ has weight at least three, $U^3$ can be replaced by $-P^6$ in the divided expression strictly below weight seven, leaving $-9P^6$. Expanding $-U^2$ cancels $P^4$ and gives the last line of (2).

It follows that $U$ starts at $2M$ with negative sign when $o(P)=M$, with just a lower bound in the early return. Here are the orders of $Z$.

* For odd $i$ and adjacent zeros, $Z=P^5+O(7M)$ by (2), with $P$ leading negative.
* For even $i$ and nonvanishing boundary use (1). Since $C=9M/2$, (2) through weight $25/4$ gives
$$
Z=b^3+a^4 b-a^6.
$$
Indeed $P^5-P^2J=P^2(b^3+abP)+O(13M/2)$. The coefficient at $6M$ is $-\beta-1$. If this vanishes, $b=-a^2-s^{2p}$ through $2p$ leaves $-a^4s^{2p}$ at $25M/4$.
* Otherwise $Z$ starts as $b^3$. For odd separated $i$ or $i=4$ this has weight less than five. For vanishing $u\ge5$, $3n_b=6p$ and $m>10/9$. In $P^2(P^3-J)$ the term $P^2 abP$ costs at least $4M+2p>6p$, and $2M+C>6p$ also. The square $J^2$ starts no earlier than $6M>6p$.

Thus $Z$ starts at weight $r$ with sign $c$ in the table. For the early return its weight is $27/7<4$, sign negative.

At $t=0$ restore the negative unit at $j+1$ and omit the split at $j+2$ for the second response. The terms at issue are $b^3-P^4$ through $\min(3n_b,4M)$, as follows directly from the comparison for $I_{j+3}$. Both terminal cubes have weight at least six. This proves the $t=0$ rule including the early return.

## 3. Propagating pairs through positive units

For $h\ge0$ use the pair
$$
U_h=g_{j+2+2h},\qquad Z_h=g_{j+3+2h},\qquad M_h=3^h M.
$$
Here $U_0=U$ and $Z_0=Z$. Primes in this section mean advancing the index once. Measure weights in units of $M_h$ on the right. The bounds $o(U_h)\ge2M_h$ and $o(Z_h)\ge(27/7)M_h$ persist. Outside the early return the first sign stays negative at weight two and the second weight stays at least four. The updates in these latter cases are
$$
\begin{aligned}
U'&=U^3+U^4-Z^2+O(9) &&(h=0),\\
U'&=U^3+U^4+U^5-Z^2+P^{27}+O(31/3) &&(h=1),\\
U'&=U^3+U^4+U^5-Z^2+O(31/3) &&(h\ge2),\\
Z'&=Z^3+Z^4-(U')^2+O(19) &&(h=0),\\
Z'&=Z^3+Z^4-(U')^2+O(18) &&(h>0).
\end{aligned} \tag{3}
$$
The fifth power at weight ten matters in the second update. In the early return use just $O(9),O(18)$ throughout.

**Audit of old terms.** Compare (G) two positions apart by evaluating the lower equation at $s^3$. Use supported lifts and [scalar tripling](../../../../exploration/tripling.md). The term at an old position $d<n$ in the comparison from $n$ to $n+2$ costs $o(g_d)L_{n-1-d}$ or $o(g_d)3^{n-d}$ at a zero. The direct cost is $L_{n-1}$. The following bounds spell out the margins.

* For the $U$ comparison ($n=j+2+2h$), the position $j+1$ costs $L_{2h}/3^h$ or more in current weights. This gives 9, 9, then at least 12. At $h=1$ the degree-27 term of $-\Delta_2$ is $+1$, giving $P^{27}$. The next three coefficients vanish. Directly evaluate $D_4(1,Z)-D_2(1,Z^3)$ at degrees 27 through 30 by the two binomial differences, giving residues $-1,0,0,0$ (checked in [intermediate.py](intermediate.py)). At $j$ the zero costs at least $9\cdot3^h$. The earlier zero at $i$ costs at least $9\cdot3^{j-i}o(g_i)/M$.
* For the $Z$ comparison ($n=j+3+2h$), $j+1$ costs at least 21 using $L_{2h+1}/3^h$, and $j$ costs at least 27. Earlier zeros cost still more. For the direct terms in the two comparisons use $18p/M$ and $27p/M$ respectively. The latter is at least $729/38>19$.
* For unit positions before $j$, the $U$ comparison costs at least $12p/M$ from odd positions and $12p/M$ from even positions, using the prefix bounds in §2. For $i=4$ use $18p/M$ instead. This exceeds $31/3$ since $m\le92/81$ outside $i=4$ and $m\le38/27$ there. For the $Z$ comparison, odd positions cost at least $24p/M$ and even positions at least $18p/M$, improved to $36p/M$ for both at $i=4$. For the even positions before $j$ when $i$ is even one can use $24p/M$. When $i$ is odd and $m=28/27$, the only weaker bound comes from the even position $i+1\le j-2$. Its index $2a$ has $a\ge2$, so use $L_{2a}/3^a\ge21$ instead of 9 (check $a=2,3,4$ then advance by three).
* From pairs already formed after $j+1$, in the $U$ comparison previous $U$ entries cost at least 12, and previous $Z$ entries at least $3\cdot27/7>10$. In the $Z$ comparison previous $Z$ entries cost at least $6\cdot27/7>19$, previous $U$ entries at least 18. The immediately preceding $U_{h-1}$ in this last bound can cost exactly 18 ($L_2=27$). This is why the last line of (3) has strict cutoff 18.

**New terms and the divided cube.** The $U$ update adds $-D_1(1,U)-D_0(1,Z)$, giving the indicated terms. In the $Z$ update the immediately preceding $U$ contributes $+U^9/3$ through weight 19 exclusive, since the old scalar is $-\Delta_0$ and the next possible exponent is ten. The new terms are $-D_1(1,Z)-D_0(1,U')$. The divided cube $-(U')^3/3$ cancels the old fraction below 19 since $U'=U^3+O(8)$, choosing a lift with the same agreement. This use of a lift is legitimate even though the coefficients of the unreduced product need not be balanced. For the early return both fractions are outside the strict cutoff 18. These comparisons imply the claimed bounds by induction, since $U^3$ costs six and $(U')^2$ costs twelve.

For the early return $Z^3$ leads at every step since $3(27/7)<12$. In all other cases start a block with $U$ leading negative at weight two and $Z$ leading with coefficient $c$ at weight $4<r\le25/4$. Only the initial block can have $r\ge6$.

## 4. The three-step map

Measure all weights in the scale at the start of the block. Use $X=U'$, $W=Z'+X^2$, $D=U''$, $\delta=Z''-D^2$. By (3), $X$ starts negative at six and $W$ starts with coefficient $c$ at $3r$. Indeed the first block has $3r\le18.75<19$, and subsequent blocks have $3r<18$. Hence $Z'$ starts negative at 12. Since $D$ starts negative at 18, $Z''=(Z')^3-D^2+O(48)$ starts positive at 36.

For the first block put $E=P^{27}$, and otherwise $E=0$. Equation (3) gives
$$
D=X^3-X^2W-W^2+E+X^5+O(31).
$$
Here $X^4-(-X^2+W)^2=-X^2W-W^2$. Since $\delta=(Z')^3+(Z')^4+D^2+O(54)$, if $r\ge5$ this yields
$$
\delta=W^3+X^5W-X^3 E+X^3 W^2+O(49). \tag{4}
$$
At weight 48 the $X^8$ in $(Z')^4$ cancels the $-X^8$ from the fifth power in $D$. With $o(W)\ge15$, all squares and cross terms from $D-X^3$ cost at least 54. Stopping (4) strictly below 48 would miss the precision needed for $r\ge6$, since the next step multiplies by a term of weight 90.

For $4<r<5$ just $W^3$ leads at $9r$, since $30+3r>9r$, $18+6r>9r$ and $45>9r$.

The third step has $U'''=D^3+D^2\delta-\delta^2+O(90)$ by (3). Therefore
$$
Z'''=\delta^3+D^5\delta+O(\min(144,54+2o(\delta))), \tag{5}
$$
where $o$ in this display is measured in block weights. This follows by expanding $(D^2+\delta)^3-(U''')^2$ and using $o(\delta)>36$. For $r<5$ the cube wins, giving $27r$ with coefficient $c$.

For $r\ge5$ work strictly below weight 139. In (5) we may replace $D^5$ by $X^{15}$ because $D-X^3$ has weight at least 27. The operator $L(z)=z^3+X^{15}z$ is additive. The isolated term $-X^3 E$ in (4) really occurs in the first block. Its image is
$$
-X^9 P^{81}-X^{18}P^{27}=O(144),
$$
since $X=-P^6+O(8)$ and the two leading powers cancel. This explains why deleting the old term prematurely gives an incorrect intermediate coefficient even when the final prediction agrees.

* If $r>5$, $X^5W$ leads in the rest of (4) at $30+3r>45$ (the quadratic term costs $18+6r>30+3r$). Its image therefore starts at $120+3r$ with sign $c$, because $X^{20}$ has positive sign. Dividing by 27 gives $5+(r-5)/9$.
* At $r=5$ we have the adjacent initial case. Here $U=-P^2+O(5)$, $Z=P^5+O(7)$, $X=-P^6+P^8+O(9)$ and $W=P^{15}+O(19)$. Thus $W^3+X^5W=5P^{47}+O(48)$. Its image starts at 137 with negative sign, since $P$ starts negative. This is the exceptional return $137/27$.

The result of each block is again in the stated domain, now with $r<6$, so the induction closes. Intermediate steps have normalized second weights four with signs negative then positive.

## 5. Reading out the changed word

At $t\ge1$ take $h=t-1$. Restore the final negative constant at $Z_h$. Its variation $Z$ is unchanged. The new first response is $A=U'-Z^2$ by the difference of the two $D_0$ terms. The second response uses the $Z'$ comparison with $-D_1(-1,Z)$ instead of $-D_1(1,Z)$ and the last square omitted. The cancellation of the divided cube persists with $A$ since $A=U^3+O(8)$ outside the early return. Thus $B$ starts as $Z^3$ whenever $3o(Z)$ is below the applicable cutoff in (3). This covers every step including the first. In the early return $3o(Z)<12$ while $A^3$ costs at least 18.

For $r<6$ the field cube of $A$ is later. A current second weight $r$ gives $o(R)/q=mr$ because $3M_h=mq$. At $h=0$ with nonvanishing even first position, the remaining tie or reversal must be computed through weight $75/4$. There $R=Z^3-U^9$ since the omitted terms start at 19 or later. Now $U^3=-a^6+O(7)$ by (1) and (2), so $Z-U^3=b^3+a^4 b$ through $25/4$. Its coefficient at six is $-\beta$. If that vanishes its first term is $-a^4s^{2p}$ at $25/4$. This proves the exceptional $t=1$ line and completes the classification.
