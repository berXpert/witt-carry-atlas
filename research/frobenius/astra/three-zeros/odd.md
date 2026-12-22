# Odd last zero

Continue the notation and dependencies of [the even cases](positions.md). Let $k_*=(h+1)/2$. A uniform row $(d,s)$ below gives order $3^{1+k-k_*}d$ and sign $s$ at every $k\ge k_*$. Write $T=g_{h+2}$ and $V=g_{h+3}$. Uniformity follows when $T$ starts at $(d,s)$, $o(V)>3d/2$, and the old terms before $T$ in the comparisons at $h+2+2l,h+3+2l$ cost strictly more than $(3d,9d/2)3^l$. Indeed the next $T$ then starts as $T^3$, the next $V$ still exceeds the threshold by the pair comparison, and the same cube leads the terminal discrepancy. The comparison at $T$ omits the last square for the readout. The first response costs more than $3d/2$, so both cubes of that response are later. Previously formed pairs obey the strict bounds by the $L$ table.

## Odd $j$

Put $D$ equal to the scale from the adjacent table for $(i,j,j+1)$ and $l=(h-j-2)/2$. Use the uniform row $(4D3^l,-)$. Here is a direct window proof. From the odd-$j$ pair argument the weight at $j+1+L$ is $D H(L)$ for $L>0$, with negative sign for odd $L$. Thus $g_h$ and $g_{h+1}$ start negative at $A=2D3^l$ since the omitted-split term in the latter begins no earlier than $2A$. At $h+1+L$ for $L>0$ the pre-$h$ portion costs at least $D H(2l+2+L)=3A H(L)/2$. The zero costs $3^L A$. In the remaining unit run the odd lengths therefore have the unique initial split at $h+1$, negative at $A H(L)$. Both cubes are later and the terminal changes do not affect that split at the second response, whose length is $3+2(k-k_*)$.

## Even $j=2v$

Let $Q=3^v$. Call the excluded even-pair class (odd $i$ and $j-i\equiv3\bmod6$) early. In it use $N_0=28Q/27$ and $r_0=27/7$ as lower scale and second weight from the pair proof. Otherwise use the ordinary pair data.

* If $h=j+1$ outside the early class return $(2N_0,-)$ uniformly.
* If $h=j+1$ in the early class take $a=o(g_{j+1})$ through $2Q$, with any larger bound if unresolved. Return $(\min(2a,4Q),s)$ uniformly, with $s=+$ exactly for $a=2Q$.
* Otherwise set $l=(h-j-3)/2$, $N=3^lN_0$. Let $r$ be the old **internal** second weight at step $l$. It is $27/7$ throughout the early case. Otherwise it is four off multiples of three and $F^{l/3}(r_0)$ on those multiples. If $r<6$ return $(2rN,-)$ uniformly.

For the first two cases compare with the old $U_0,Z_0$. Changing $h$ to zero replaces $U_0$ by $P=U_0+g_h+g_h^2$ of order at least $\min(o(g_h),2N_0)$. This lower bound is attained when the first argument is smaller. In $T$ the old split at $h$ changes only at $3o(g_h)$ or later, and $U_0^2$ costs at least $4N_0$. Thus $-P^2$ wins except for the competing early $Z_0$ at $4Q$ negative. Equal negative coefficients give a positive result. In $V$ the old $U_1$ costs at least $6N_0$ and changed splits cost at least $\min(6o(g_h),4o(P),2d)$, strictly above $3d/2$. The old comparisons before $h$ have costs at least $18N_0,27N_0$ in the initial pair scale by the history bounds of the double-zero proof at $Z_0,U_1$. The zero and $P$ cost at least $9o(g_h),9o(P)$ initially and meet the corresponding strict bounds on both sides at all steps.

For $h=j+3+2l$, put $a=g_h=Z_l$ and $b=U_{l+1}+a^2$. Now $P=a+b$, $o(b)\ge6N$. If $r<6$ then $P$ leads as $a$. At $T$ compare from $h$ omitting the new splits. The old contribution costs at least $\min(3r,18)N$, the zero at least $3rN$, so $-P^2$ wins. At $V$ the comparison from $h+1$ omitting $h$ costs at least $18N$ (its lower row is $b+a^3/3$), and the remaining terms cost at least $4rN$. Earlier history bounds at $T,V$ start at $54N,81N$ by the old $Z_{l+1},U_{l+2}$ comparisons. The new zero and $P$ satisfy the same uniformity test as above.

## The three exceptional odd endings

The only remaining case has $l=0$, active even $i$, $\beta=2-(j-i)/2$ in the field. For $k=k_*$ the order is $75N/2$ if $\beta=1$ and $36N$ otherwise, always negative. For $k\ge k_*+1$ use the [middle rule](proof.md#low-and-middle) anchored at $V$ with $M=9N$.

| $\beta$ | $c$ | Residual weight | Residual sign |
|---:|---:|---:|---:|
| 1 | $-$ | $25/6$ | $-$ |
| 0 | $+$ | $49/12$ | $-$ |
| $-1$ | $+$ | $49/12$ | $+$ |

To verify the small gaps put $x=U_0$ and use units of $N$. Then $b=x^3+O(8)$, negative at six. From [the even active pair expansion](../two-perturbations/proof.md#2-initial-pair-for-even-j), writing $f=g_j$,
$$
 a=-(1+\beta) f^6-f^4s^{2Q}+O(>25/4),\qquad b=-f^6+O(>25/4).
$$
Here $O(>d)$ means strictly later than $d$. Indeed the old increment is $\beta f^2-s^{2Q}$ through $9/4$, its cube has next exponent at least $27/4$, and $x=-(f+\text{increment})^2+O(3)$. Thus $P=a+b$ starts at $25/4$ for $\beta=1$ and six otherwise.

As above $T=-P^2+O(18)$. Now $V=b^3+O(24)$ since in the comparison with $h$ omitted the old comparison error costs at least 27. Put $Y=g_{h+4}$. Comparing from $T$ gives $Y=T^3-V^2+O(48)$ by the old bounds above ($h,P$ both cost at least 54). This also proves the shortest readout. At $\beta=1$, $Y+V^2$ starts as $-P^6$. Otherwise $Y-V^2$ starts as $(b^2-P^2)^3$ and $b^2-P^2=-a(a-b)$. The latter product has weight $49/4$ and sign negative, positive for $\beta=0,-1$ respectively. Division by nine gives the table. For the middle test before $h$ the old costs at $V,Y$ are at least $81N,162N$. The zero at $h$, $P$ and $T$ cost at least $162N,126N,108N$ in the first comparison and $486N,162N,252N$ in the second. For subsequent steps the same minima follow from $L_{2d}/3^d\ge9$, $L_{2d+1}/3^d\ge21$ (the last inequality follows from the first three odd rows). Thus the middle result iterates.
