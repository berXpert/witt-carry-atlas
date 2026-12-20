# Two consecutive units and the 8m barrier

[Follow-up on the 32 opposite-sign stems](opposite-stems.md)

[Insertion reduction](insertion-boundary.md) · [Signed scan](two_units.py) · [Polynomial checks](two_units_identity.py) · [Growth question](growth.md)

**Paper argument pending independent review and Lean verification.** The first of the three remaining histories admits an exact sibling separation law. One branch can still get past that separation. The results here do not establish the universal barrier.

## Setup and conclusions

Take a safe unit-ending p with $(d,e)=(2s,3s)$, put $m=3s$, and use $b=\operatorname{lc} A(p)$, where lc means the coefficient at the *lowest* degree. By [07](tie-spectrum.md), s is even. For $a=\pm1$ put
$$
 w=pa,\quad Z=w0,\quad F=A(wb),\quad Y_a=A(w0bb0),\quad f=o(F),\quad t_a=o(Y_a).
$$
The [three-halves transition](../lean/WittCarryAtlas/Ternary/RunTransitions.lean) makes both w ties at depth m with the same trigger b. Their zeros preserve m and safety. We ask whether either $t_a$ can reach $8m$.

**First split.** Write $\eta=\operatorname{lc} B(p)$. Then
$$
 \boxed{Y_1-Y_{-1}=b\eta X^{19s}+\text{higher terms}.}
$$
Both branches agree below $19s=19m/3$. If they survive to that degree, at least one stops there. Both can stop there with opposite signs. The sign of the difference identifies the surviving digit if one coefficient is known.

**Second split.** Write $p=rc$, where c is a unit. Call it an opening if $r=ui$ with i a unit and u empty or zero-ending. In this case $k=d(u)=s/2$, so $m=6k$.

| History | Test |
|---|---|
| r ends in zero, or r ends in two units | $t_a\ge8m$ iff $f\ge4m$. Below this threshold $t_a=4m+f$ with the sign of F. |
| Opening, $f\ne15k$ | $t_a=\min(24k+f,39k)$ |
| Opening, $f=15k$ | $t_a\ge39k$. The exact test for strict inequality is below. |

In original signs define $N=A(p)-bA(r)^2$. At an opening with $3o(N)\ne14k$,
$$
 \boxed{t_a>39k\iff a=c=-i\quad\text{and}\quad
 N=-\operatorname{lc}(A(u))X^{5k}+\text{higher terms}.}
$$
Section 3 gives the additional test at $3o(N)=14k$, where a second cancellation is possible. Both tests use only earlier coefficients. Since $39k=13m/2$, failure of the test settles the barrier for that branch. Section 4 explains why the trapped ratio $5/3$ reappears.

For example, p = `12` has $s=2$, $m=6$, $b=-1$. The short words `1210220` and `1220220` have first terms $+X^{38}$ and $-X^{39}$. The threshold is 48. With p = `11021012`, the split occurs at 684 and the second sibling reaches 704, beyond the opening threshold 702. The depth here is 108 and the barrier is 864.

## 1. A polynomial comparison at any safe unit-ending tie

Let $A=A(w), H=B(w), L=C(w)-A^3$. Then $F=H-bA^2$ has order greater than $2m$. Use [07's strict comparisons](tie-spectrum.md) with $P(w)=3m,Q(w)=2m$. They imply $o(L)\ge9m/2$ after removing divided powers of orders $6m$ and $9m$. At Z the first two coordinates are
$$
 x=A+H,\qquad j=A^3+L-AHx.
$$
Here $o(j)=3m$, $C(Z)\equiv H^3$ below $9m$ by the [shift to C](scale-nine.md), and normalized ghost 3 at Z vanishes below $9m$ by comparison with ghost 1. In fact $P(Z)=4m,Q(Z)=2m$.

The [short expansion](insertion-boundary.md#2-the-transfer-calculation-for-the-upper-branch) below $8m$ reads
$$
 Y_a\equiv H^3+x^5-x^7-x^4j-x^2j-bj^2-bx^6.
$$
For a direct check use the exact unit formula for $B(Zb)$ and subtract $b(j-bx^2)^2$ to obtain $A(Zbb)$. The last zero adds $B(Zbb)$, which agrees with $-b x^6$ below $8m$. Indeed ghost 3 at Z is late, the index-2 scalar cost starts at $b x^6$ with next term at degree $10m$, and the index-1 cost at $j-bx^2$ starts at $8m$. The divided cube of $A(Zbb)$ is late since its order is at least $4m$ before cubing.

Substituting $H=bA^2+F$ gives the following identity modulo $X^{8m}$.
$$
 \boxed{Y_a\equiv A^4(1-bA)F+F^3-A^2(1+bA)L+AFL.}\tag{1}
$$
The [symbolic check](two_units_identity.py) uses the lower weights $(2,4,9)$ for $(A,F,L)$ with cutoff 16. This calculation needs only the tie, for either sign. In particular $Y_a$ has order strictly greater than $6m$.

For siblings put $P_0=A(p),Q_0=B(p)$. The difference of their first coordinates is $P_0^2$, of order $4s$. Their sum is $-Q_0$. Their H difference starts at $8s$ by [04d](../lean/WittCarryAtlas/Ternary/Siblings.lean). Consequently
$$
 F_1-F_{-1}\equiv bP_0^2Q_0\pmod{X^{8s}}.
$$
The multiplier $A^4$ has order $12s$, first coefficient 1 and sibling difference of order at least $13s$. Since $f>6s$, varying that multiplier cannot affect degree $19s$. The difference of cubes starts at $21s$, and all L terms start at or beyond $39s/2$. This proves the signed first split.

## 2. Tracing L back three positions

Use the [normalized notation](growth.md) $L_j=a_j-\phi a_{j-2}$, $\phi f=f(X^3)$, with scalar cost $\psi_j=D_j(b,X)-D_{j-2}(b,X^3)$. The comparison is modulo the additive subgroup $3\mathbb Z_{(3)}$ until all divided powers are accounted for. The update is
$$
 L_j(vd)\equiv L_{j+1}(v)-\psi_j(d,A(v)).
$$

We need $o(L_5(v))\ge18Q(v)$ for safe v. Here is one way to extend the strict [07 windows](../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean). Start at $L_9$ with the inclusive cutoff $192Q$ by the same proof as `Safe.row_five` using `windows` at 3 instead of 2. The odd cutoffs increase by four. Descend as follows.

| Row | Required lower bound | Maximum required in units of the previous depth | First unit cost degree |
|---|---:|---:|---:|
| 8 | $54P$ | 324 | 729 |
| 7 | $54Q$ | 216 | 243 |
| 6 | $18P$ | 108 | 189 |
| 5 | $18Q$ | 72 | 81 |

Use $P'\le3Q,\ Q'\le P,\ P\le4d,\ Q\le2d$ and the [06.1 scalar table](tripling.md). Zero costs start at $3^{j-1}$, later than required. The same bounds at the empty word follow by taking the difference of the two initial scalar costs. Each line thus follows from the preceding row bound for the shorter word.

By the unit scale equations $P(r)=3s,Q(r)=2s$. Also $d(r)=s$ by the unit table if r ends in a unit, or by the high zero rule otherwise. The empty r would give $P(r)=4$, impossible here. At w the divided powers begin at $6m=18s$. Hence in degrees strictly below $18s$,
$$
 L\equiv L_2(w)\equiv L_4(r)-\psi_3(c,A(r))-\psi_2(a,A(p))\equiv L_4(r),
$$
since the two corrections start at $21s$ and $18s$.

* If $r=v0$, then $Q(v)\ge s$ and $d(v)\ge s$ by the zero formula for $Q(r)$. The shift from $L_5(v)$ and the zero correction both vanish below $18s$.
* If $r=ui$ with u unit-ending, $Q(u)=s,P(u)=2s$, so $d(u)\ge2s/3$. The index-4 unit cost begins at $27d(u)\ge18s$.
* At an opening, $Q(u)=s,P(u)=2s$ again. Now $k=d(u)=s/2$ by the high rule. For $z=A(u)$,
$$
 \boxed{L\equiv z^{27}\pmod{X^{36k}}.}
$$
Indeed $\psi_4(i,Z)\equiv-Z^{27}$ through degree 35 for either sign by the finite binomial calculation in the symbolic check. The shift subtracts this term.

In the first two cases (1) reduces to $A^4(1-bA)F+F^3$. Since $f>2m$, the first summand leads whenever $f<4m$. Both summands vanish below $8m$ otherwise. In the opening case the additional term $-A^2 L$ begins at $39k$ with coefficient $-\operatorname{lc}z$. This proves the order table including the possible collision at $f=15k$.

## 3. The opening test

Normalize b to 1 by multiplying the row coordinates and appended digits by b. All formulas respect this joint sign change. In this section and the next, the letters denote normalized quantities. Use weights in units of k. Write $z=A(u),x=A(r),P_0=A(p),Q_0=B(p)$. Thus $o(x)=2$ with leading sign $-i$. Put $N=P_0-x^2$, of order strictly greater than 4 since $P_0$ has first sign 1.

We first need $C(r)-x^3$ to vanish **through** weight 9. Below 9 the verified index-zero comparison suffices. At 9 use
$$
 L_2(r)\equiv L_3(u)-\psi_2(i,z).
$$
If $u=v0$, then $d(v)=k$ and $e(v)\ge4k/3$ from $Q(u)=2k,P(u)=4k$ and the unequal-order rule. Thus $P(v)>2k$ and $L_4(v)$ vanishes through 9. The zero correction $\psi_3(0,A(v))$ starts with $A(v)^9/3$, and $\psi_2(i,z)$ starts with $-z^9/3$. The difference of these ninth powers divided by three vanishes at weight 9 because the leading signs coincide. Use identical integral representatives for those signs or lift stability before reduction. For empty u the initial $L_3$ starts with $X^9/3$ and z starts with $-X$, again giving zero. Divided powers at r start at weight 12 or later.

It follows that $Q_0=x^3+cx^4$ through weight 9 by the unit formula. Also $C(p)=P_0^3$ below weight 18. Expanding $F=B(pa)-A(pa)^2$ through weight 15 gives
$$
 F\equiv P_0^3-Q_0^2-aP_0^2Q_0
 \equiv N^3+(c-a)x^7+aNx^5-aN^2x^3.
$$
Set $n=o(N)/k>4$ in ordinary degree notation. The four displayed weights are $3n,14,n+10,2n+6$ when $a\ne c$, and the weight-14 term disappears when $a=c$.

* If $n<5$, the cube comes before both mixed terms. The only way to reach 15 is $n=14/3$ and $a=-c$. In this case the last term is beyond 15.
* If $n\ge5$, reaching 15 requires $a=c$. At weight 15 the coefficient is $(1-ai)N_{5k}$ since $x_{2k}=-i$. It must equal the first sign of z to cancel $-A^2L$ in (1). Thus $a=c=-i$ and $N_{5k}=-z_k$.

Undoing the normalization gives the test in the introduction and the following **exact alternative in original signs** at $3o(N)=14k$. Here $x=A(r)$, $z=A(u)$, $N=A(p)-b x^2$. Then $t_a>39k$ iff $a=-c$ and
$$
 N^3+b(c-a)x^7+aNx^5\equiv z_k X^{15k}\pmod{X^{15k+1}}.
$$
The test requires a whole interval of agreement, including the first collision at $14k$. It would be invalid to discard it based on the leading degrees alone.

## 4. The ordinary survivors come from a short list

Continue in normalized signs with $a=c=-i$, $o(N)=5k$ and $N_{5k}=-z_k$. At u put $j=B(u), g=C(u)$. Use $x=j-i z^2$, $o(j)>2k$ and the unit formula to get, in weights through 5,
$$
 N\equiv g+(i-c-1)z^4+z^5-(c+1)i z^2j-(c+1)j^2.
$$
At empty u we have $o(j)=4$ and $o(g)=6$ in these weights. Neither possible digit satisfies the test. Otherwise write $u=v0$. We have $d(v)=k$, $3e(v)\ge4k$. Put $H_v=B(v)$. The [shift to C](scale-nine.md) gives $g=H_v^3$ through weight 5, since $Q(v)\ge4k/3$ and all relevant strict cutoffs exceed 5. If v ends in a unit, $j$ agrees with $z^3$ through weight 3 by the zero identity and the index-zero comparison.

* $c=1,i=-1$. The quartic coefficient in the displayed expression is zero. For unit-ending v we need $3e(v)=5k$ and the first sign of $H_v$ opposite that of z. Thus the trapped ratio $5/3$ returns. For empty v, j starts above weight 3, which fails the test. For $v=g_0 0$, $e(v)>2k$ and j agrees with $B(g_0)^3$ through weight 3. Indeed the zero shift at $g_0$ has $Q(g_0)>2k/3$ by safety if there was a rise, and $Q(g_0)\ge k$ otherwise. The other divided powers start later. If $o(j)<3$ then $z^2j$ leads before 5. Otherwise the test needs $j_{3k}=-z_k$, forcing $d(g_0)=e(g_0)=k$ with equal signs, so the zero did not raise the order. Here $z$ agrees with $A(v)=A(g_0)+B(g_0)$ at weight 1.
* $c=-1,i=1$. We need $g+z^4\equiv z_k X^{5k}$ through weight 5. Consequently $3e(v)=4k$ with a specific further cancellation. This possibility is retained even though the scan found no such survivor.

These restrictions concern the ordinary $n=5$ survivors. The separate $n=14/3$ alternative can already arise at the level of its input order. For example, a unit-ending v with $e(v)/d(v)=14/9$ gives a term of weight $14/3$ from $H_v^3$ in the $c=1,i=-1$ case. It still has to pass the polynomial test.

## 5. Reproduction and remaining targets

~~~sh
g++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o /tmp/ghost-s
g++ -O3 -std=c++17 exploration/power_tree.cpp -lgmp -o /tmp/tree-s
/tmp/tree-s 12 7 > /tmp/depth-s
python3 exploration/two_units.py /tmp/depth-s /tmp/ghost-s --length 10 --jobs 7
python3 exploration/two_units.py /tmp/depth-s /tmp/ghost-s --targeted --jobs 7
python3 exploration/two_units_identity.py /tmp/depth-s /tmp/ghost-s
~~~

The depth tree supplies the candidate list and f. For each p the minimum of the unit-child depths reads $\min(e,2d)$, which determines the required ratio exactly. The original full scan batched the two short-word evaluations per parent in a C++ loop over the same `fast_suffix.cpp`. The reproduction script supplies a Python driver. It independently reads both parent signs and checks both directions of the opening test. The scan counts words with leading zeros. No graph minimization or random sampling is used.

| Observed split through parent length 10 | Parents |
|---|---:|
| Common order below $19s$ | 2,448 |
| Both end at $19s$ with opposite signs | 1,230 |
| Exactly one goes beyond $19s$ | 10,112 |
| Total, all with the predicted signed difference | 13,790 |

Of the 27,580 branches, 15,392 had $L=0$ below $6m$ by the history criterion, and every one gave $t_a=4m+f$. Among 12,188 opening branches, 7,206 ended below $39k$, 4,902 at it, and 80 above it. All 80 passed the ordinary test. Of these, 64 had the $5/3$ source and 16 the equal-order source without a rise. No branch reached $8m$. The maximum $t_a/m=361/54$ occurred for example at p = `211122`, $a=2,b=1$, $m=54,f=145$. The separate polynomial checker compared every coefficient of (1) below $8m$ and of L below $6m$ on 356 branches through parent length six. No finite scan proves the bounds.

**Additional $14/9$ probes.** There were 256 stems v through length ten with $9e(v)=14d(v)$. Take $p=v0ic$ with opposite signs $i=-c$, $b=c$, $a=i$. These 512 branches had $3o(N)=14k$ and gave the following distribution for $f/k$ by direct integral ghosts.

| $f/k$ | 14 | 379/27 | 383/27 | 43/3 | 388/27 |
|---|---:|---:|---:|---:|---:|
| Branches | 256 | 144 | 16 | 48 | 48 |

Half cancelled at $14k$. None reached $15k$. This separate scan measures F only. The resulting orders for Y follow conditionally on the paper argument.

**Next goals.** Outside openings the remaining inequality is $d(pab)<4m$ for the indicated trigger. Even the restricted [three-digit growth conjecture](growth.md) at r would imply $d(rcab)<9s=3m$, a stronger bound. At openings study how long the two sides of (1) can continue cancelling after weight 39. The target is to find a nonzero term before weight 48. The opposite-sign gap and double-zero histories of the [original reduction](insertion-boundary.md#3-tracing-the-possible-failures) remain separate.

**Suggested Lean order.** Prove the short expansion and (1) at an arbitrary safe unit-ending tie, then the signed $19s$ separation. The longer ghost windows and the exact scalar comparison through degree 35 are needed only for the second split. Keep the final inequality and all experimental counts outside those statements.
