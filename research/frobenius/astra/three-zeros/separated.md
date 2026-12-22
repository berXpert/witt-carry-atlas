# Remaining even endings and the digit rule

These are the cases with even $h$ not in [the two closed tables](positions.md). In this file $B_0$ denotes an order bound, distinct from the response $B$.

* For odd $j$ with $h=j+1+2l$, $l\ge1$, use $D$ from the adjacent table at $j+1$ and $B_0=2D3^l$.
* For even $j$ in the early class ($i$ odd and $j-i\equiv3\bmod6$), use $B_0=4\cdot3^{h/2-1}$.

Measure just $p=\min(o(g_h),B_0)$ from the word **before** the third zero. At $k=h/2$ return order $\min(4p,3B_0)$, positive exactly at equality. At $k_0=h/2+1$ and later use the following rules.

1. If $4p\ne3B_0$ use $M=p$, $r=3B_0/p$, sign negative. For $r<4$ multiply the first order $3rM$ by three per step. For $4<r<5$ use the middle rule with $c=0$. For $r>5$ use the high rule. There is no equality at five.
2. If $4p=3B_0$ use the middle rule with $M=p,c=-1$. Here $l=1+3b$. At $b=0$ use $r=38/9$ positive. At $b>0$ write $b=3^v b'$ with $3\nmid b'$. Then
$$
 r=4+\frac{1-3^{-3^v}}9,\qquad \sigma=b'\pmod3.
$$
For example the first four residuals are $38/9$ positive, $110/27$ positive, $110/27$ negative and $998/243$ positive. The sign applies at the exceptional steps $k-k_0\equiv2\bmod3$.

## Reduction to the equality

Write $a=g_h$, $P=g_{h+1}=a+w$, so $w$ is the increment with the last unit split omitted and the divided cube subtracted. Let $U=g_{h+2}$, $Z=g_{h+3}$. In both cases $w$ starts negative at $B_0$. For odd $j$ this is the odd-length $2l+1$ window after the second zero, with only the initial split contributing, and $o(a)\ge 2B_0/3$. For even $j$ put $N=(28/27)3^{h/2-1}$, so $B_0=(27/7)N$. Here $a$ is the old first pair entry and $w=Z_{\rm old}+a^2$, with $o(a)\ge2N=14B_0/27$.

For odd $j$, before adding splits at and after $h$, (G) at $h+2,h+3$ has costs at least $2B_0,3B_0$, respectively. The second leads negative by the odd window. Hence $J=U+P^2$ costs at least $2B_0$ after the zero and divided terms. The $P^4$ in $Z$ cancels with the square of $U$. All remaining new terms cost more than $3B_0$ since $5p>3B_0$ and $2p+2B_0>3B_0$. At the shortest readout the fourth power instead contributes $-P^4$ and both terminal cubes are later than the minimum.

For even $j$ the old pair comparisons at $h,h+1$ omitting the split at $h$ give
$$
 J=a^3-awP+O(9N),\qquad
 Z=w^3+P^5-P^2J-J^2+O(\min(7p,18N)).
$$
As in the [third-zero comparison](positions.md#third-zero-comparison) the divided cubes are combined first. Since $6p>3B_0$, $4p+B_0>3B_0$ and $2p+9N>3B_0$, the difference $P^2(P^3-J)$ is later than $3B_0$. Thus $Z$ again starts negative at $3B_0$. The shortest case follows as before.

In both cases $U$ has order $2p$ negative if $p\le3B_0/4$, and order strictly above $3B_0/2$ otherwise. In the latter case the low theorem with actual scale $\min(o(U)/2,B_0)$ therefore gives the stated powers of three. In the former case $J$ costs at least $3p$ when the high test is needed. For even $j$ the upper weight is $81/14<6$, and neither 4 nor 5 is possible since $B_0=4\cdot3^a$ and $p$ is even. For odd $j$ the weight is at most $9/2$.

For the history test the zero at $h$ and $P$ have orders at least $p$, costing at least $9p,21p$ respectively in the two comparisons, with the permitted second-step exception. For even $j$ the older costs are at least $27N,54N$, or $7B_0,14B_0$, by the early pair estimates one step later. These suffice in each branch since the middle uses $p\le3B_0/4$ and high uses $p<3B_0/5$. For odd $j$ the earlier costs are at least $9B_0,27B_0/2$. Indeed the entry $j+1$ costs $D L_{2l+1},D L_{2l+2}$. At $j+1+a'$ with $0<a'<2l$ use $D H(a')$ and $L_{2l+1-a'},L_{2l+2-a'}$. For positions before $j$ use the same bounds as the adjacent history test, scaled by $3^l$, and $D\le2Q$. These inequalities hold at later steps with the corresponding scale multiplier. The zero at $j$ is later.

## Why the equality is special

Equality needs $8\mid B_0$, hence $4\mid D$ for odd $j$. The table permits $D=16Q/9$ or $4Q/3$ (the inactive value $5\cdot3^{u-1}+3^{(u+1)/3}$ is twice an odd number). For $D=4Q/3$ the target $3B_0/4$ is $9/8$ of the even window $4D3^{l-1}$. Through that target the post-zero part of $a$ is exactly $(1-l)g_{j+1}^{4\cdot3^{l-1}}$ by the one-zero window calculation applied after $j$. Older terms are strictly later since they cost at least $(8/9)3^{(h/2)}$, which is strictly above the target. Thus equality is impossible here.

For $D=16Q/9$, write $j=2v_0+1$. Then $i=2u$ is active, $v_0-u>0$, $1-(v_0-u)\ne0$ in the field. Put $S=g_{i+1}$ and $T=S^{3^{v_0-u-1}}$. Thus $o(T)=D/4$. Start the old run after $j$ with $x=g_{j+2}, y=g_{j+3}$. In weights of $D$ we claim
$$
 x=-T^8+O(2+1/8),\qquad y=-T^{18}-T^{22}+O(>11/2).
$$
Indeed $f=g_j=\pm T^4+O(9/8)$, $G=g_{j+1}=f+z$ with $z$ starting as $-T^6$ at $3/2$ by the odd window. In the comparison for $x+G^2$, the history before $j$ costs strictly more than $7/2$ (the last even unit costs $9/2$, earlier units satisfy the one-zero lower bounds). Thus $x+G^2=f^3-fzG+O(>7/2)$. In the pre-$j$ part at $j+3$ only $i+1$ contributes through $11/2$, giving $-T^{18}$. Indeed later odd and even positions before $j$ cost at least six by the $16/9,8/9$ bounds, the direct and pre-$i$ terms cost at least $27/4$, and the second scalar term at $i+1$ costs at least $27/4$. The remaining terms through $11/2$ combine as $G^5-G^2(x+G^2)$, whose first contribution is $f^4 z$ at $11/2$. This proves the claim.

Use the pair comparison with $j$ odd. The old costs for the two comparisons are at least 9 and 18 in current weights at every step. At $j,j+1$ this follows from the monomial and $L$ tables, and before $j$ from the adjacent history estimates shifted back one position (the last even position costs $27D/2$ in the first comparison). Each block of three therefore starts again at weights $(2,9/2)$ with signs $(-,-)$, by the middle rule. Intermediate second weights are four. As $a$ is the second entry at step $l-1$, equality is equivalent to $l=1+3b$.

## A short digit calculation

In any such block let $N=27^bD$ and denote its initial entries again by $x,y$. Work in units of $N$. Write $X=x'$, $W=y'+X^2$, $D_2=x''$, $\delta=y''-D_2^2$. The [block calculation](proof.md#high-and-the-extended-cutoff) gives the following shorter comparisons.
$$
\begin{aligned}
 X&=x^3+O(8),& W&=y^3+O(18),\\
 D_2&=X^3-X^2W+O(27),&
 \delta&=W^3+X^5W+O(45),\\
 x'''&=x^{27}+O(72),&
 y'''&=y^{27}-x^{45}y^9+x^{60}y^3+O(135).
\end{aligned}
$$
For the last line $\delta$ has weight $81/2$, so $y'''=\delta^3+X^{15}\delta+O(135)$ by expanding the square. Terms in $\delta^2$ first cost $54+81=135$. In $X^{15}$ the relative error of replacing $X$ by $x^3$ is at least six, and in $X^{20}$ at least two. The latter margin suffices since $120+27/2=133.5$. Old terms at weight 27 of $D_2$ do not enter.

Let $t$ be the fourth root of $-x$ with positive leading sign, of weight $1/2$. It exists recursively since $4$ is invertible and $N$ is even. Write $v=-y/t^9$. The next fourth root agrees with $t^{27}$ up to relative weight at least 18 in the old scale. In relative shifts strictly below $1/2$ of the **new** scale, the last line therefore sends
$$
 v\ \longmapsto\ v^{27}+t^{18}v^9+t^{24}v^3.
$$
The first seed satisfies $v=1$ in this window since $t^9=T^{18}$ through weight $11/2$ by Frobenius. To track the iteration, represent a shift $a$ by $t^{2a}$, $0\le a<1/2$, using formal rational exponents with powers of three in their denominators. These have unambiguous distinct orders in the perfect closure, or one may clear denominators by a common Frobenius. The shift operator $L$ sends $a$ to $(1+a)/3$ on these monomials. This respects the truncation. The update is $1+L+L^2=(1-L)^2$. Thus after $b>0$ blocks the first correction has shift $(1-3^{-3^v})/2$ and coefficient $-2b'=b'$ by expanding $(1-L)^{2b}$ in characteristic three.

Finally at the new zero $a=y$, $w=x^3+O(8)$, $p=9N/2$. In the new pair
$$
 Z+U^2=y^4+x^9+O(>19)
$$
in units of $N$. Indeed the omitted old comparison gives $w^3$ through 19, $P^4-y^4$ starts no earlier than $39/2$, and $P^5$ is later. Equivalently the right side starts as $t^{36}(v^4-1)$. The first correction retains its sign since $4=1$ in the field. At block zero the seed term $-T^{22}$ gives relative gap one and positive sign. Dividing the gap by $9/2$ proves the residual rule.
