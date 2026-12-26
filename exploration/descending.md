# Descending pairs and the first discrepancy from a cube

**Later progress.** The [cube comparisons](../research/chapter16/revisit/README.md) now follow under explicit windows. The [sign of the descent](../research/chapter16/guard/descent.md) is determined on this domain. The converse and the order bound remain open.

[Discovery log](../DISCOVERIES.md) · [Data](descending.csv) · [Symbolic check](block_identity.py) · [Word experiment](descending.py)

**Research draft after 04c.** The first section summarizes the Lean result. The rest is a new calculation with explicit hypotheses and finite tests. It does not prove the unrestricted word conjecture.

[Cycle 23 update](../research/chapter16/origin/README.md) · [Converse filters](../research/chapter16/converse/README.md) · [Formal forward calculation](../research/chapter16/descentlean/README.md)

[The two companion branches](../research/chapter16/balance/README.md) now have an exact transfer rule on qualifying trees.

## The criterion from Lean

Take a ternary word $w$ with finite $d>e$. Use $A,B,C$ for its first three Witt difference coordinates and primes for the zero extension. Let $q=d+2e$ and let $o$ denote order at zero. Lean proves $d'=e$ and $B'=C-AB(A+B)$. The product starts at $q$ with coefficient $A_d$. Consequently [zero_iff_aux_gt](../lean/WittCarryAtlas/Ternary/ZeroPrediction.lean) gives

$$
 (e'=q\ \land\ B'_q=-A_d)\quad\Longleftrightarrow\quad o(C)>q.
$$

The sign is essential. If $o(C)=q$ and $C_q=-A_d$, the result has coefficient $-2A_d=A_d$ at $q$. The order prediction survives and the sign prediction fails.

The [prescribe_difference](../lean/WittCarryAtlas/Ternary/Difference.lean) theorem allows any $A,B,C$ for an unrestricted Witt suffix. Taking $A=X^2$, $B=X$ and $C=AB(A+B)$ makes $B'=0$. A proof must exploit reachability from the normalized word experiment.

## Why compare C with a cube?

Since $d>e$, we have $3d>d+2e$. Thus $A^3$ vanishes through degree $q$. The strict bound on $C$ is equivalent to the same bound on

$$
 R=C-A^3.
$$

For all 960 selected words the first term of $R$ occurs at exactly $7e/2$. The order of $C$ itself varies. At 1022, $C$ begins at 39, matching the leading term of $A^3$, and $R$ first appears at 42. At 101022 the two contributions to $C=A^3+R$ cancel at 84. Looking only at $o(C)$ hides this regularity.

| Word | $d$ | $e$ | $q$ | $3d$ | $o(C)$ | $o(R)$ |
|---|---:|---:|---:|---:|---:|---:|
| 1022 | 13 | 12 | 37 | 39 | 39 | 42 |
| 101022 | 28 | 24 | 76 | 84 | $>84$ | 84 |
| 102011 | 29 | 24 | 77 | 87 | 84 | 84 |
| 1020102011 | 125 | 96 | 317 | 375 | 336 | 336 |
| 10101010102011 | 480 | 384 | 1248 | 1440 | 1344 | 1344 |

## A conditional explanation for the exponent

Write $w=zbb$ with $b=\pm1$. Let $(x,j,u,v,L)$ be the first five Witt coordinates of the difference row at **$z$**, before the two digits. Thus $x=A(z)$, $j=B(z)$ and $u=C(z)$. Use $m=o(x)>0$ and assume

$$
 o(j)\ge3m,\quad o(u)\ge6m,\quad o(v)\ge9m,\quad o(L)\ge18m.
$$

Give these five variables weights $1,3,6,9,18$. The two-digit calculation below gives the following formula through degree $21m$ for **either** sign.

$$
 C(zbb)-A(zbb)^3
 \equiv L-u^3+x^{12}(j^3-v+x^9)
 \pmod{X^{21m+1}}.
$$

It also gives $B(zbb)=-b x^6$ through degree $6m$, so $e=6m$. Two further input comparisons suffice to isolate the first term of the discrepancy.

$$
 o(v-j^3)>9m,\qquad o(L-u^3)>21m.
$$

Then $R\equiv x^{21}$ through degree $21m$. Its first coefficient is $x_m^{21}=x_m$, and its order is $21m=7e/2$. In particular, **under these hypotheses** and for $d>e$ finite,

$$
 (e'=d+2e\ \land\ B'_{d+2e}=-A_d)
 \quad\Longleftrightarrow\quad
 d<9m=3e/2.
$$

Indeed $o(R)>d+2e$ is precisely $21m>d+12m$. This argument also describes the boundary. At $d=9m$ the predicted order and sign cannot both hold. Beyond it, $C$ contributes earlier than the product. No example of either situation is known from this sample.

## Derivation and precision

Work over integral lifts. Write $P_i(a)=a^{3^i}/3^i$ and

$$
 f_{b,i}(a)=\frac{(b+a)^{3^{i+1}}-b^{3^{i+1}}}{3^{i+1}}
 -\frac{(b+a)^{3^i}-b^{3^i}}{3^i}.
$$

Let $a_i$ be the ghost component of the difference row divided by $3^i$. Thus $a_i=\sum_{s=0}^i P_{i-s}(r_s)$ where $r=(x,j,u,v,L,\ldots)$. These are normalized ghosts, distinct from the coordinates themselves. For a unit append, the new suffix is the old suffix plus $[b]$ with its first coordinate removed, by the [append calculation](../lean/WittCarryAtlas/Witt/Append.lean). Removing that coordinate subtracts its Teichmüller ghost and divides the shifted ghost by 3. Subtracting consecutive normalized suffix ghosts gives

$$
 a'_i=a_{i+1}-f_{b,i}(x).
$$

For $i=0$ the normalized difference is simply the new first coordinate. This is the residual update in the [carry notes](../ternary/divisibility/witt-divisibility.md). Perform divisions before reduction. Replacing an integral lift by a congruent one changes each divided power by a multiple of 3, by the binomial theorem.

Put $T=A(zb)=j-bx^2$ and $J=B(zb)$. Then

$$
\begin{aligned}
J &= u+P_1(j)+P_2(x)-f_{b,1}(x)-P_1(T)\\
  &\equiv u+b x^4+x^5-x^7-b x^8+b x^2j^2-x^4j\pmod3.
\end{aligned}
$$

This one-digit identity uses no order bounds. It explains the existing sibling difference by subtracting the two signs. Under the weight assumptions $W=A(zbb)=J-bT^2$ has weight at least 5, since the quartic terms cancel.

With $G=B(zbb)$ the exact second shift gives

$$
\begin{aligned}
 G&=a_3-f_{b,2}(x)-f_{b,1}(T)-P_1(W),\\
 C(zbb)&=a_4-f_{b,3}(x)-f_{b,2}(T)-P_1(G)-P_2(W).
\end{aligned}
$$

Here and in the first line for $J$, equalities hold when using the corresponding integral output lifts. The congruences suffice for computations with any consistent representatives.

- Through weight 9, $a_3$ contributes only $v$ and $P_1(W)$ is absent. The first term of $G$ is $-b x^6$.
- Through weight 21, $a_4$ contributes only $L$ and $P_2(W)$ is absent. Terms of weight at least 10 in $G$ first affect $G^3/3$ at weight at least $6+6+10=22$. Changing the lift of its low coefficients is harmless by lift invariance.
- In characteristic three the ordinary cube $W^3$ through weight 21 needs only $W$ through weight 7. This shortcut is for the undivided cube.

[block_identity.py](block_identity.py) expands these expressions for both signs with rational coefficients. It rejects denominators still divisible by 3 when a reduction is required. After subtracting $W^3$ the surviving polynomial is $L-u^3+x^{12}j^3-x^{12}v+x^{21}$. The script checks the polynomial algebra. A Lean proof still needs the two shifts, truncation bounds and input conditions.

## How we selected and checked the words

The [04c search](../lean/tools/zero_search.py) supplied 349 distinct words. At length ten the [saved graph](../ternary/pairs/pairs243.txt) flagged 634 words with strictly descending labels. They overlap the earlier set in 27 words. We added four longer probes, $(10)^{k-1}1022$ and $(10)^{k-1}2011$ for $k=5,6$. The total is $349+634-27+4=960$.

The label 244 means above 243. The length-ten selection excludes 2,624 words with both labels capped. Two of the longer probes deliberately test double overflow. The selection does not exhaust all descending words.

The [experiment](descending.py) uses the [integer ghost recurrence](../ternary/pairs/ghost.py) to recompute $A,A(w0),A(w00)$, form $B,B'$ and recover $C=B'+AB(A+B)$. It checks the order and sign of $R$, and the zero-child order and sign separately. A second pass computes the first five difference coordinates at each prefix $z$ from the ghosts of its suffix $y$, using $g_i(y)-3g_{i-1}(y)$ for $i>0$. Coefficients modulo $3^5$ suffice through coordinate 4 because the largest diagonal divisor is $3^4$. This pass tests the input comparisons directly.

- All 960 words satisfied the predictions and all 960 corresponding prefixes satisfied the stated hypotheses.
- The largest $d/e$ observed was $125/96$. The largest child second order was 1,248. The largest observed discrepancy order was 1,344.
- In the [CSV](descending.csv), import word as text. A blank C_order means vanishing through the listed cutoff. This occurred 120 times. The column slack is $9m-d$.

## What the graph adds, and what remains

The graph has 64 vertices with first label strictly larger than the second. Tracing **every** incoming path of three digits to them yields 238 paths, 119 ending in 011 and 119 in 022. Each path starts at a vertex with pair $(m,2m)$ reached only by a nonzero final digit. The endpoint has $e=6m$. In the 196 paths with an exact endpoint $d$, the graph also gives $d<9m$. The other 42 paths have an overflow label for $d$.

These are facts about the saved graph, conditional on its correctness as a representation of all continuations. They give no coefficient bounds by themselves. The unrestricted problem now has three concrete targets.

1. Determine whether a descending word must be $s0bb$ with $s$ a unit-ending tie. If there are other shapes, analyze those separately.
2. Prove the stated input comparisons at $z=s0$. The normalized row comparisons in the [divisibility draft](../ternary/divisibility/witt-divisibility.md) are a possible route. Preserve their restriction to prefixes before an exceptional step.
3. Prove $d(s0bb)<9m$ in the descending case or find a boundary example. Here $m=d(s0)$. This is a bound on a repeated nonzero continuation. The [other 3/2 question](../OPEN-QUESTIONS.md#can-a-zero-raise-the-order-by-half-or-more) concerns a zero after an equal-order pair.
