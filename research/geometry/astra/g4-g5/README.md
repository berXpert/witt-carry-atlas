# Independent review of G4 and G5

**Both claims pass mathematical review.** I found no missing placement or sign in the reviewed argument in [Vela’s argument](../../two-run-excess-review.md) at the reviewed commit. G4 classifies equality of orders, including empty runs. G5 uses **later minus earlier** at the origin. Reversing this convention reverses both signs. No new Lean result is claimed.

| Role | Revision |
|---|---|
| Review base, fetched main | `55a25d28ba9e0c680610804aecd9e7fad6bc2927` |
| G3 and prefix updates, Astra | `2ec586d8932c798adce307442c3f0925e076a641` |
| G4 and G5, Vela | `64e43b5d84d9ac085cd21ba901fdcea6de18fac4` |

The two target commits were read as separate inputs. They are not ancestors of this review base. Equation references (1)–(11) refer to Astra's proof in `research/geometry/astra/two-run-excess/README.md` at the listed revision. [Reproduction and exact cutoffs](checks.md) also work before integration.

## G4 · Complete equality classification

Use low-to-high $w=1^a2\,1^b2$, with $a,b\ge0$, $2=-1$ in the field, and $d_c=\operatorname{ord}_z A_w(c+z)$. [Reflection](../../../../geometry/three-points.md) identifies $d_{-1}$ with $d_0$. In agreement with G4,
$$
 d_0=d_1\quad\Longleftrightarrow\quad
 a,b\text{ even and }(a+b)/2+\mathbf 1_{a>0}\ne0\quad\text{in }\mathbb F_3.
$$
The odd cases use G3. The even cases need no total-26 computation and no placement lemma.

**Check of the virtual first digit.** Write $W(2i+1)=2\cdot3^i$, $W(2i+2)=4\cdot3^i$. In the differenced centered ghosts (1) the direct term at index $n$ is $D_{n-1}(1,z)-D_{n-1}(-1,z)$. Its boundary coefficient is $2(-1)^{n-1}=-(-1)^{n-1}$. Thus the virtual digit is positive in the run convention with a minus sign on each split. This replacement is only for the leading calculation. The actual constants at positive indices are $a$ negatives, zero, $b$ positives and a final negative. Indeed at one the zeroth coordinate emits a carry of one, the ones preserve that carry, and the first negative stops it. The readout constant is zero.

For a unit list $C$ of length $l$ the [run law](../../../../ternary/orders/run-law.md) gives the multiplier
$$
 \lambda(C)=
 \begin{cases}
 -C_1&l\ \text{odd},\\
 C_1-\sum_{i\text{ even}} C_i&l\ \text{even}.
 \end{cases}
$$
For completeness, every internal split costs at least the full weight. Only odd/odd splits tie, each with the preceding odd multiplier raised to an even power. This gives the even sum above. At the intervening zero $-D_0(0,Z)=Z-Z^3/3$ preserves the entering term. Write $d=a+1$ for the virtual first length. After $l\ge1$ digits of the next run, the pre-zero terms cost at least $W(d+1+l)$, whose ratio to $W(d)W(l)$ is $9/8$ if both lengths are even and $3/2$ otherwise. The zero itself costs at least $3^lW(d)>W(l)W(d)$. This proves that the second run starts independently at the stated scale even when the first boundary coefficient vanishes.

In particular with $C=(+1,(-1)^a)$ and $D=(1^b,-1)$ in repetition notation, the coefficient at $W(a+1)W(b+1)$ is
$$
 \lambda(C)^{W(b+1)}\lambda(D).
$$
**Editorial finding.** At the review base the [parity note](../../two-run-parity.md#the-centered-run-bound) used the wording “product of the virtual-run multipliers”. A literal product gives the wrong sign. For $(0,0)$ the multipliers are $-,+$ but the coefficient at one is $+1$ at degree four. Vela correctly uses the even power in G4. The integration corrects this sign and preserves the nonvanishing test.

**Check of even lengths.** Write $a=2u$, $b=2v$, $n=u+v$, $q=3^n$. Both virtual runs have odd length. The centered coefficient at $4q$ is $+1$ if $b=0$, otherwise $-1$, since only the first digit of the second run determines its sign. At zero the first negative is at the odd slot $2u+1$. The $n+1$ even slots contain $n$ positives and one negative, with sum $n-1$. The true first digit is negative at $a=0$, positive otherwise. Subtracting gives $-n$ or $2-n=-(n+1)$ in the field. If this vanishes, $d_0>4q=d_1$. Otherwise equality follows at $4q$.

**Check of strictness.** When either length is odd the centered lower bound is $4W(a+b+2)/3$. With just one odd length, the origin multiplier is nonzero. With both odd, put $m=(a+b+2)/2$, $h=(a+1)/2$, $q=3^{m-1}$. The origin coefficient is $5-m$ at $4q$. When zero, (3) first permits $14q/3$, with coefficient $-\sum_j x_j K_j$. For $\mu_m=0$ one has $\sum_{j>i}x_j=\mu_i$. Reversing the sum gives $\sum_{i<m}(1-x_i)\mu_i=2\mu_h=h$. If this also vanishes, $m=3M+2$, $h=3H$, $1\le H\le M$. G3 gives $5q+2\cdot3^M<16q/3$ since $2<3^{2M}$. This use of G3 is independent of the finer G5 comparison.

**Counting corollary.** At total $a+b=2n$ the numbers of equalities and of equalities having the same signs follow by separating $u=0$, $0<u<n$ and $u=n$.

| $n\bmod3$ | Equal orders | Equal orders and signs |
|---|---:|---:|
| 0 | $n$ | $\max(n-1,0)$ |
| 1 | $n+1$ | 2 |
| 2 | 1 | 0 |

At odd total both counts are zero. The empty pair gives no equality. The pair $(6,0)$ does, despite identical residues of both lengths modulo six.

## G5 · All distinct placements

For the last odd class write $a=6H-1$, $b=6(M-H)+3$, $q=3^{3M+1}$, $L=3^M$, and let $A_H$ denote this origin polynomial. Fix $1\le H<J\le M$ and set $\Delta=t^{-5q}(A_J-A_H)$. I obtain these **first two** nonzero shifts, with no intervening terms. The first is G5. The second and the [endpoint correction](endpoint.md) await independent review.

| Earlier index | First signed monomial | Second signed monomial |
|---|---|---|
| $H=1$ | $+t^{6L}$ | $+t^{8L}$ |
| $H\ge2$, $B=2\cdot3^{M+2H-1}$ | $-t^{B+2L}$ | $-t^{B+3L}$ |

### Same input and sufficient precision

At pair $j=3H$ both words have the same first $2j-1$ digits, all positive. The provisional last digit is negative for both readings, so they have exactly the same two input polynomials
$$
 X=O_j=A_{1^{2j-1}},\quad R=E_j^-=A_{1^{2j-1}2}.
$$
For $J$ this is a sibling readout. Its actual positive slot $j$ will be used in S. For $H$ the negative slot is retained in D. Set $r=3^{j-1}$, $P=t^{-2r}X$, $T=t^{-5r}R$, $G=3^{M-H+1}$. The normalized rules (8) come from the signed sibling calculation (6), with $R$ read before selecting the continuation. In D the intermediate quantity $V=R^3+O(t^{18r})$ is sufficient because the substitution into $O_{j+1}^5V$ costs $30r+18r$. Thus both rules have strict upper cutoff $\gamma r$ in the normalized output, $\gamma=1,3$ respectively.

By (10) the common prefix used $H-1$ SD blocks. At $H=1$, $T=-1+t^2+O(t^3)$. At $H\ge2$ it starts at $d=2\cdot3^{H-1}$ with sign positive. Indeed the first step removes the constant and each SD preserves the sign of the lowest positive term while tripling its degree by (9). At every step the ratio of degree to scale decreases by three. In either case $o(T)<r/3$.

**Check of Vela's two units.** Before $j$ all $x_i=1$, so $K_j$ counts $i\equiv1\bmod3$ in $[1,3H-1]$, giving $H$. In the earlier path $x_j=-1$ gives $\mu_j=3-j=0$ in the field. Thus $K_{j+1}=H-1$. Taking $x_j=+1$ here would use the wrong odd polynomial. The expansion $(-1+p)^5=-1-p+O(p^2)$ gives the claimed local correction sign. Either $K$ can vanish, but their difference is always one.

**Error audit.** Write $F(Z)=Z^3$ and $L_\gamma(Z)=Z^{3\gamma}-Z^\gamma$. There are $2(M-H)+1$ remaining steps, of which $M-H+1$ are D. The two lists have the same multiset, so their purely additive outputs agree on the entire common input. Expanding at each step as $L_\gamma$ plus the error evaluated on that path's **actual** input gives an exact sum of transported errors by additivity. No linearization in a perturbed input is needed.

At step $k$ from the split, starting at 1, the incoming scale is $r\,3^{k-1}\prod_{i<k}\gamma_i$. Thus (9) places every error from $k\ge2$ at final degree at least $2rG$. For the first correction the lowest-power choice in each later map transports by $G/\gamma_1$ with positive sign because $2(M-H)$ steps remain. Any other choice costs at least $2rG$. This includes $J=H+1$ and $J=M$. There is no comparison when $M=1$.

### Direct comparison without counting the two units

Let $Q=t^{-6r}O_{j+1}$ on the retained negative path. The preceding argument and (8) give, strictly below $rG$,
$$
 \Delta=\big(P^{15}-Q^5\big)^{G/3} T^G+O(t^{rG}).
$$
Indeed the first corrections are $(P^5+1)T$ and $(Q^5+1)T^3$. Cubing the former makes the additive constants identical. By (4), $Q=P^3-t^{2r}P^4+O(t^{4r})$ because the retained $R$ costs at least $5r$. Hence
$$
 \boxed{\Delta=-t^{2rG/3}P^{16G/3}T^G+O(t^{rG}).}
$$
The sign comes from $5=-1$ in the field. Since $P$ starts at $-1$ and $16G/3$ is even, the leading sign is the opposite of the common input's sign. Substitution of $r,G$ gives G5, including its direction.

For $H=1$, $P=-1+t^6+O(t^7)$ by (5)'s seed computation. The product $-P^{16}T^3$ starts with $1+t^6$ because the two corrections add to $-2=1$. This gives the second positive term. For $H\ge2$ the first two terms of $T$ are positive at $2\cdot3^{H-1},3\cdot3^{H-1}$. The seed has coefficients $+1,+1$ at 2 and 3 by the small ghost computation through degree 48. No upper Frobenius branch from the first can reach the second, and both shifts are strictly below the initial error threshold six. Thus each SD preserves the two signs and triples the two shifts. The first possible relative correction of $P^{16G/3}$ costs $2rG/9>L$, so it cannot change either. Both shifts lie below $rG$.

[Endpoint extension](endpoint.md) gives one more degree, where ignoring the old terms in (4) can fail. The strict comparison above, and therefore the review verdict, do not require it.
