# Scaling and composition in the ternary Witt Carry Atlas

[Chapter 20](../README.md) · [Current checks and coverage](../CHECKS.md) · Historical research note

Research note · 30 December 2026

**Main result.** Starting at 35, two families of digit blocks act by 2 and 3 in arbitrary order on the three finite orders. A second family allows 4 and 5, but changes which scaling laws are available next. A proposed induction below explains the complete composition table, including all twelve exceptional entries. This is a research proof awaiting independent review, with no new Lean verification.

## 1. Convention and experiment

Write the ordinary base-three digits of an integer low first, keeping the width. Thus 35 has word 2201. Appending a block $b_0…b_{l-1}$ to a width-$n$ word adds $3^n\sum b_i3^i$. For example 01 adds $3^{n+1}$. Following [Chapter 15](https://github.com/berXpert/witt-carry-atlas/blob/main/research/chapter15/README.md), measure the coordinate $n+1$ of $(1,w,0)+[t]$. Its polynomial $A_w$ has profile $G=(v_0,v_{-1},v_1)$, the vanishing orders. The first two agree by the reflection $t\mapsto-1-t$. A block has factor $k$ on a seed if the resulting profile is exactly $kG$. We require all three seed entries to be positive for the scale census. The sole excluded seed is 40, with profile $(12,12,0)$. Its computed entries remain in the CSV.

All 81 seeds of width four were tested against all 120 nonempty blocks of lengths 1 through 4. Each of the 9,720 resulting profiles agreed with a separate computation using the previous full polynomial census. The new program computes truncated integral ghost equations locally at 0 and 1, retaining the first nonzero term. A zero truncation is never accepted as an order.

| Appended block | Factor on 35 | Seeds with that factor out of 80 |
|---|---:|---:|
| 01, 02 | 2 | 75, 74 |
| 11, 12, 21, 22 | 3 | 34 each |
| 0012, 0021 | 4 | 75 each |
| 0011, 0022 | 5 | 75 each |

Twenty-six seeds satisfy all ten entries. Exactly 31, 35, 58 and 62 agree on the full 120-block record of common factors, with a single marker for any failure of uniform scaling. For these four seeds a further 972 blocks of lengths 5 and 6 produced zero disagreements, hence a common 1,092-block record. This does not mean they have equal profiles. Even 35 and 62, both $(10,10,8)$, become $(18,18,30)$ and $(18,18,16)$ after a single 1. Both outcomes count as a failure of uniform scaling.

| Seed at width 4 | Original | 01 | 11 | 0011 |
|---|---|---|---|---|
| 8 | (5,5,4) | (10,10,8) | (25,25,20) | (25,25,20) |
| 34 | (8,8,8) | (16,16,16) | (24,24,24) | (40,40,40) |
| 35 | (10,10,8) | (20,20,16) | (30,30,24) | (50,50,40) |
| 36 | (5,5,18) | (10,10,36) | (12,12,54) | (25,25,90) |

## 2. Geometry loses arithmetic history

At 35 all 100 ordered pairs of the ten blocks produce uniform scaling. In 88 cases the factor equals the product of the factors seen separately on 35. All 12 exceptions occur when a four-digit block precedes a pair of nonzero digits.

| First block | Then 11 | Then 12 | Then 21 | Then 22 |
|---|---:|---:|---:|---:|
| 0011 or 0022 | 12 | 12 | 12 | 12 |
| 0012 | 12 | 14 | 12 | 15 |
| 0021 | 15 | 12 | 14 | 12 |

A matched comparison isolates the missing information. The paths 0101 and 0012 from 35 reach 2465 and 5138, both at width eight with profile $(40,40,32)$. Append 12 to each. The new numbers 48392 and 51065 have profiles $(120,120,96)$ and $(140,140,112)$. Consequently **there is no deterministic update of the three orders alone** even when width and the appended block are known.

A further scan covered all 162 blocks of length seven beginning with 00 and ending in a nonzero digit. Every one scaled 35 uniformly. Factors were 2, 4, 5, 6, 8, 10, 12, 13, 14, 15, 16 and 18. Three selected repeats gave the following exact orders, evaluated through width 18.

| Block | One application | Two applications | Relative to 35 after two |
|---|---|---|---:|
| 0001022 | (130,130,104) | (1560,1560,1248) | 156 |
| 0001212 | (140,140,112) | (1960,1960,1568) | 196 |
| 0001222 | (150,150,120) | (2250,2250,1800) | 225 |

In the first case just appending a zero to the first output drops the profile to $(120,120,96)$. The other two repetitions match the square. No infinite iteration claim is made for these three blocks.

## 3. A sufficient condition for indefinite composition

Work separately at each point with local order $v$. Use the zero-padded output suffix $y$ starting at the readout coordinate and the Witt residual $r=y-Vy$. Its first coordinate $A=r_0$ is the response. Write $S$ for the coordinate shift. Use the [Atlas residual identity](https://github.com/berXpert/witt-carry-atlas/blob/main/exploration/residuals.md)
$$
r' = Sr+D_b(A),\qquad D_b(X)=S([X]+[b])+[X+b]-[b].
$$
Here 2 represents $-1$, and $+$ on vectors means Witt addition. Put $L_{2h}=2·3^h$, $L_{2h+1}=4·3^h$. The previous note's scalar bound and seed proof are included in the replay. Specifically $D_0(X)=[X]$ for the zero digit. For a sign $b$,
$$
v_X D_{b,j}≥L_j,\quad D_{b,0}=-bX^2,\quad
D_{b,1}=bX^4+X^5+O(X^6),\quad
D_{b,2h}=-bX^{2·3^h}+O(X^{2·3^h+1}).
$$
Also $D_{b,3}=bX^{12}+O(X^{13})$. For clarity, these leading terms follow from the normalized ghost
$$
H_j=F_j-F_{j+1}+X^{3^{j+1}}/3^{j+1},\quad F_j=((X+b)^{3^j}-b^{3^j})/3^j.
$$
Use the coefficient product in the previous note. At $j=2h$, $k=2·3^h$, $h≥1$, the only product factor contributing at valuation $h$ is $i=3^h$. The product difference is $-3^h$ modulo $3^{h+1}$. Multiplying by $-b/k$ gives $b/2=-b$ in the field. At $j=3,k=12$, the analogous factor is $i=9$, giving $b/4=b$ after reduction. At $j=1$ direct expansion gives coefficients $-14b,-14$ at degrees 4,5. Earlier powers have strictly higher reduced order at these degrees since $3^{j-i}L_i>L_j$, using the lifting argument of the previous note.

We will repeatedly use weighted homogeneity. If input coordinate orders are bounded below by $c_j$ with $c_{j+1}≤3c_j$, the same is true of Witt sums. When the inequality at a particular step is strict, carry terms from lower coordinates have strictly higher order than the bound at that step.

Define two sufficient conditions, with $d=v(A)>0$ and $q=3^h$.

* **C** requires $v(r_j)≥d L_{j+1}/5$ for $j≥1$.
* **E** requires $v(r_{2h})=dq$ and $v(r_{2h+1})>3dq/2$ for every $h≥0$.

E implies C. The conditions are checked locally and must hold at each of the three points for the profile statement. We do not claim these two conditions classify every seed.

### From C, block 0b doubles and establishes E

One zero keeps order $d$ and shifts the high bounds to $dL_{j+2}/5$ for $j≥1$, since the new term is $[A]$ and the first required high bound is $2.4d<3d$. After a sign, at even index $2h$ the shifted bound is $2.4dq$ and the scalar term has order $2dq$. At odd index the bounds are $3.6dq$ and $4dq$. All lower-coordinate carries are above the required orders. This proves E with first order $2d$.

### From E, two arbitrary signs triple and preserve E

After the first sign the even coordinates have order strictly greater than $1.5dq$ and the odd ones exactly $3dq$. Indeed the shifted even input to an odd position has order $3dq$, below the scalar bound $4dq$. After the second sign the even coordinates have order $3dq$ from the shift, with scalar order strictly greater than $3dq$. Odd positions have order strictly greater than $4.5dq$, with scalar order greater than $6dq$. These comparisons respect the weighted carry bounds. Thus E holds again at $3d$.

### From C, two zeros then two signs multiply by four or five and preserve C

A second zero still preserves $d$ and gives bounds $dL_{j+3}/5$ at $j≥1$. At index 1 the shifted term has order at least $3.6d$ and the first Witt carry has order at least $2.4d+2d$. For $j≥2$ use the weaker bound $3d$ at index 1 for weighted homogeneity, since the target at index 2 is $7.2d<9d$.

Write $X$ for the resulting first coordinate and $U$ for the residual after the next sign $b$. Then
$$
U_0=-bX^2+O(s^{3.6d}),\qquad U_1=bX^4+X^5+o(s^{5d})
$$
in a local parameter $s$, where a fractional lower bound is rounded up. The shifted term at index 1 has order at least $7.2d$, and the carry from index zero exceeds $5d$. In general $v(U_j)≥dL_j$. The next sign $c$ gives
$$
U_1-cU_0^2=(b-c)X^4+X^5+o(s^{5d}).
$$
Opposite signs give factor 4 and equal signs factor 5. Every higher coordinate has order at least $dL_{j+1}$ by the shift and $2L_j≥L_{j+1}$. Thus C holds for either outcome.

### Why five followed by the nominal three gives twelve

Take $c=b$ and call the resulting residual $W$. Then $v(W_0)=5d$, $v(W_1)=6d$ and $v(W_2)>12d$. Indeed $U_2$ starts with $-bX^6$ and $U_3$ with $bX^{12}$ by the strict shifted bounds. At index 2 the latter cancels $-bU_0^6$, while lower carries have order greater than $12d$. One more sign gives first order $6d$ and second coordinate order greater than $12d$. A final sign therefore gives exactly $12d$. This explains all eight exceptions in the last two rows of the figure.

### The other four exceptions and a complete two-block rule

Take $c=-b$ instead, giving the fourfold block. Follow it by signs $a,e$. I obtain
$$
\text{total factor}=
\begin{cases}
12 & e=b,\\
14 & e=-b,\ a=b,\\
15 & e=-b,\ a=-b .
\end{cases}
$$
This holds under C. Here is the additional calculation. Write $o_k$ for terms of local order strictly greater than $kd$. Direct integral ghost expansion gives $D_{b,2}(X)=-bX^6+o_9$ and $D_{b,3}(X)=bX^{12}+X^{15}+o_{15}$, independently checked in scalar.py. The same expansions hold for $U_2,U_3$ since the shifted inputs at those positions have orders at least $10.8d,21.6d$. At index 2 lower carries have order at least $12d$ and at index 3 at least $18d$.

After the opposite sign, the first three coordinates satisfy
$$
W_0=-bX^4+X^5+o_5,\qquad
W_1=-bX^6-bX^8+o_9,\qquad
W_2=-bX^{12}+X^{15}+o_{15}.
$$
In the last expression the substitution $U_0=-bX^2+O(s^{3.6d})$ into the sixth power is valid to the displayed precision because the sixth power is a square of a cube in characteristic three. The carry bounds are $12d,18d$ at coordinates 1 and 2 here, respectively. For the residual $V$ after sign $a$, the first coordinate is $W_1-aW_0^2$, giving
$$
V_0=-bX^6-(b+a)X^8-abX^9+o_9,\qquad V_1=-bX^{12}+X^{15}+o_{15}.
$$
Indeed $D_{a,1}(W_0)$ starts at order $16d$ and lower carries have order at least $18d$. The last sign gives $V_1-eV_0^2$. Its order is $12d$ if $e=b$. When $e=-b$ it reduces to
$$
-(b+a)X^{14}+(1-ab)X^{15}+o_{15}.
$$
The two choices of $a$ yield precisely 14 and 15. This completes the derivation of the ordered table for any seed satisfying E at all three points.

### Seeds and consequences

The previous seed calculation gives $v(r_j)≥L_{j+1}$ for the word 22, with first orders 5,5,4. Thus 8 at width two satisfies C, and 35 and 62 at width four satisfy E by appending 01 or 02. From either seed all successions of 0b and two-sign blocks act by the corresponding products of 2 and 3. The four-digit blocks preserve C, and a subsequent 0b restores E. In particular every factor $2^a3^b5^c$ for nonnegative integers $a,b,c$ is attainable by doing the triples first, doubles second and fives last. This is a sufficient ordering, not a unique one. The scalar factors multiply in the indicated cases even though the integers and their full polynomials depend on order.

## 4. The next question

Do the four seeds 31, 35, 58 and 62 have exactly the same uniform-scaling record for every finite block? The 1,092 agreements are finite evidence. A next step is to identify the smallest additional residual data that predicts the result of every continuation. A full transition description must retain more than the three observed orders.
