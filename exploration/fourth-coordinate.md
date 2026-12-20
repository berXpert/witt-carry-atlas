# Why the second zero can recover the original scale

[First zero and the silver ratio](silver-ratio.md) · [The earlier cube comparison](descending.md) · [Fifth coordinate](fifth-coordinate.md) · [Symbolic test](block_identity.py) · [Word test](fourth_coordinate.py)

**Status.** This is a conditional argument on paper using the zero shift and factored second-coordinate identity [proved in 04e](../lean/WittCarryAtlas/Ternary/ZeroSymmetry.lean) (`differenceRow_append_zero` and `auxC_append_zero`). The fourth-coordinate results below have no Lean proof yet. They can wait until after [04f](nonvanishing.md).

## Reading one more coordinate

Write $r=(A,B,C,D,\ldots)$ for the Witt difference row at $w$, and $A_i,B_i,C_i$ for entries after $i$ zeros. Use $o$ for order at zero and assume $d=o(A)>e=o(B)>0$ are finite. Put $P=AB(A+B)$ and $q=d+2e$. The transition $r(w0)=S(r(w))+[A]$ gives

$$
\begin{aligned}
 A_1&=A+B, & B_1&=C-P,\\
 C_1&=D+P\left(C(C-P)-(A^2+AB+B^2)^3\right),\\
 B_2&=C_1-A_1B_1(A_1+B_1).
\end{aligned}
$$

Here $S$ drops coordinate zero. The formula for $C_1$ applies the 04e identity to $(B,C,D,\ldots)+[A]$.

**Weak criterion.** Suppose only $o(C)>e$. Then $o(B_1)>e$ because $o(P)=q>3e$. Thus $o(A_1)=o(A_1+B_1)=e$, giving $d_2=e$. Also $C_1-D$ vanishes through $3e$ and $o(A_1B_1(A_1+B_1))>3e$. Hence $B_2$ and $D$ agree through $3e$. Over the ternary field the leading coefficient of $B^3$ is $B_e$, so

$$
\left(e_2=3e\ \land\ [X^{3e}]B_2=B_e\right)
\quad\Longleftrightarrow\quad o(D-B^3)>3e.
$$

This isolates the second zero without requiring the exact first-zero prediction.

**Sharper correction.** If $o(C)>q$, the 04c condition, then $B_1$ starts at $q$ with coefficient $-A_d$. Now $C(C-P)$ has order greater than $6e$, while $(A^2+AB+B^2)^3$ has order $6e$. Thus $o(C_1-D)=q+6e$. In the last line above the subtracted product starts earlier, at $q+2e$, with coefficient $-A_d B_e^2=-A_d$. It follows that

$$
o(B_2-D)=d+4e,\qquad [X^{d+4e}] (B_2-D)=A_d.
$$

In particular $d+4e>5e$. Any first discrepancy of $D$ from $B^3$ at $9e/2$ is visible unchanged in $B_2$.

## A candidate explanation for the exponent

Use the [weighted calculation at a prefix](descending.md#derivation-and-precision). Write $w=zbb$ for a sign $b$ and let $(x,j,u,v,L,H)$ be the first six entries of $r(z)$. Assume $m=o(x)>0$ and give them respective lower bounds on order of $(1,3,6,9,18,27)m$. This extends the earlier calculation by one input coordinate. Let $T=j-bx^2$, $W=A(w)$ and $G=B(w)$. Then $o(W)\ge5m$, $o(G)=6m=e$, and the earlier expression for $C$ gives $o(C)\ge15m$.

The normalized ghost identity one place higher is

$$
D=a_5-f_{b,4}(x)-f_{b,3}(T)-P_1(C)-P_2(G)-P_3(W).
$$

Here $a_5$ is the fifth indexed normalized ghost at $z$ and $P_i(t)=t^{3^i}/3^i$. Use compatible integral lifts as in the earlier note. Through weight 27 only $H$ contributes from $a_5$ and the three final divided powers are absent. For the ordinary cube $G^3$ only weights through 9 of $G$ matter after reduction. The exact rational expansion for both signs gives

$$
\begin{aligned}
G&\equiv v-jx^6+bx^8-bx^6\pmod{X^{9m+1}},\\
D&\equiv H-j^3x^{18}+x^{27}+bx^{24}-bx^{18}\pmod{X^{27m+1}}.
\end{aligned}
$$

Cubing the first line in characteristic three cancels all the sign-dependent terms in the second. Thus

$$
D-B^3\equiv H-v^3+x^{27}\pmod{X^{27m+1}}.
$$

The weight bounds alone imply $o(D-B^3)\ge27m>3e$. If in addition $o(H-v^3)>27m$, the discrepancy starts at **exactly** $27m=9e/2$ with coefficient $x_m$. This extra comparison is only needed for the precise discrepancy. It is unnecessary for the order and sign at the second zero.

## Transferring the discrepancy under weaker assumptions

**Conditional, on paper.** The weak criterion concerns the order **and** coefficient together. For order alone, either nonzero coefficient at $3e$ works if there are no earlier terms. Likewise the weight bounds give the boundary coefficient
$[X^{27m}](D-B^3)=[X^{27m}](H-v^3)+x_m$.
The extra comparison is equivalent to getting $x_m$ there. A different nonzero coefficient would preserve the order, while $-x_m$ from the first summand would cancel the boundary term.

For descending $w=zbb$ the weighted calculation actually transfers this boundary coefficient to $B_2-B^3$ without assuming the sharp first-zero condition. Indeed the [weight-21 identity](descending.md#derivation-and-precision) gives $o(C-W^3)\ge18m$, and $d>e=6m$ gives $o(W^3)>18m$. Hence $o(C)\ge3e$ and $o(B_1)\ge3e$. In the formula for $C_1-D$ the bracket has order at least $6e$, so $o(C_1-D)>9e$. The last product defining $B_2$ has order at least $5e>27m$. Thus $B_2$ and $D$ agree through $27m$. The strict input comparison for the predicted coefficient and the reachability of the weight bounds remain separate questions.

## Finite checks

| Word | $(d,e)$ | $o(C-A^3)$ | $o(D-B^3)$ | $o(B_2-D)$ |
|---|---|---|---|---|
| 1022 | $(13,12)$ | 42 | 54 | 61 |
| 101022 | $(28,24)$ | 84 | 108 | 124 |
| 102011 | $(29,24)$ | 84 | 108 | 125 |
| 1020102011 | $(125,96)$ | 336 | 432 | 509 |

All 960 selected words passed, including the comparison of $H$ with $v^3$. The discrepancy at degree $27m$ had coefficient $+1$ in 478 cases and $-1$ in 482. In each case it agreed with the first coefficient of $x$.

Run from the project root with Python 3.10 or newer and SymPy for the symbolic test.

~~~sh
python3 exploration/block_identity.py
python3 exploration/fourth_coordinate.py --jobs 4
~~~

The first command checks the two weighted expansions. The second uses [the same 960 selected words](descending.md#how-we-selected-and-checked-the-words). It recomputes the prefix row through index 5, tests the input comparisons, and recomputes the descendant independently through degree $d+4e$. Vanishing through a cutoff supplies a strict lower bound on order. No all-length classification or universal reachability assertion follows from the sample.
