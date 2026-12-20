# Which cancellations land at exactly 9W/8?

[05.4 handoff](05-4.md) · [Run law](../ternary/orders/run-law.md) · [Lean 05.3](../lean/WittCarryAtlas/Ternary/RunLaw.lean) · [Independent checks](run_boundary.py)

**[Verified in Lean for normalized ternary words](../lean/STATUS.md#milestone-054-results).** The [polynomial windows](../lean/WittCarryAtlas/Ternary/RunWindows.lean), [signed fold](../lean/WittCarryAtlas/Ternary/Boundary.lean), [digit test and narrow-interval necessity](../lean/WittCarryAtlas/Ternary/BoundaryDigits.lean) are proved. The numerical sweeps and the exact later orders after a vanishing endpoint are separate computations.

## The digit test

Use maximal nonzero runs in reading order. In a run $R$ let $b(R)$ be its first digit, with $2=-1$ in $\mathbb F_3$. Its multiplier is $\mu(R)=-b(R)$ for odd length and $\mu(R)=b(R)-\sum_{j\text{ even}}R_j$ for even length, with positions starting at one. Call a run cancelled if $\mu(R)=0$. Two runs form an eligible pair when both have even length and are separated by exactly one zero.

| Cancelled runs | Criterion for $8d=9W$ |
|---|---|
| None | Never. Here $d=W$. |
| Only $C$, with no eligible neighbor | Never |
| Only $C$, with one eligible neighbor | Always |
| Only $C$, with both neighbors eligible | Exactly when $\mu(R)\ne b(C)$, where $R$ is the right neighbor |
| Exactly two | Exactly when they form an eligible pair |
| Three or more | Never |

In particular every equality requires $16\mid W$, so **$18\mid d$**. This excludes any pure power of three on the equality boundary. It follows just from the two even factors of $W$, each a multiple of four.

For example, $W=64$ for both words below. The middle run cancels. The first two runs give a contribution of $-1$ at degree 18. Raising it to the fourth power gives $+1$ at 72 before the last multiplier. The contribution spanning the middle and right runs is $-1$ at 72.

| Word grouped by runs | Last multiplier | Sum at 72 | First order |
|---|---:|---:|---:|
| `12 0 11 0 12` | $-1$ | $-1-1=+1$ | 72 |
| `12 0 11 0 21` | $+1$ | $+1-1=0$ | 76 |

The value 76 comes from direct computation. The test detects departure from 72.

## Keeping a polynomial window

Write $f\equiv_{<T}g$ for agreement at every integer degree $i<T$. For normalized rational ghosts compare modulo the additive group $3\mathbb Z_{(3)}$ with integral representatives as in 05.1–05.3. For actual response polynomials use equality of coefficients in the prime field. The strict cutoffs below matter.

Write $w=vR$ with $R$ the nonempty last run, $v$ empty or ending in zero, $l=|R|$, $W=W(v)H(l)$. Write $G_j$ for `wordGhost`. The local formula is
$$
 A(w)\equiv_{<7W/6}\mu(R) A(v)^{H(l)} + E,
$$
where $E=0$ except when $v=uS0$ and $S,R$ form an eligible pair. In that case
$$
 E=-b(S) A(u)^{H(|S|+1+l)}.
$$
One or more trailing zeros preserve the whole comparison with the same weight. An all-zero word agrees with the empty response in this window.

### Derivation from the normalized ghosts

1. **Quantitative comparisons.** For positive split lengths $a,b$, the ratio $H(a)H(b)/H(a+b)$ is 1 for odd/odd and $4/3$ otherwise. The gap ratio $H(a+b+1)/(H(a)H(b))$ is $9/8$ for positive even/even and at least $3/2$ otherwise, including zero lengths. Also $3^j/H(j)\ge3/2$ for $j>0$. These follow by parity from the formulas for $H$.
2. **The start of a run.** For $j>0$ at $v=t0$, the shifted term in $G_j(v)$ is $G_{j+1}(t)$. By `wordGhost_at` its lower bound relative to $W(v)H(j)$ is the gap ratio with $a$ the active length at $t$ and $b=j$. The zero correction costs at least $3^j W(t)$. For empty $v$ use `wordGhost_empty`, with costs $3^j$ and $H(j+1)$. Thus $G_j(v)$ is negligible below $3W(v)H(j)/2$ unless the preceding run and $j$ form the positive even/even case. At $j=0$, $A(t0)=A(t)+B(t)$ and $G_1(t)$ agrees with $B(t)$ below $3W(t)$ by lift stability and exclusion of the divided cube. Its lower bound is at least $3W(t)/2$, proving the trailing-zero assertion.
3. **Pending run of odd total length.** For $l+j=N$ odd, $R$ nonempty,
$$
 G_j(vR)\equiv_{<4W(v)H(N)/3}-b(R) A(v)^{H(N)}.
$$
   Unroll `wordGhost_append` over the actual digits only. The initial $G_N(v)$ is negligible by step 2. Every proper split after $h$ digits costs at least $W(v)H(h)H(N-h)$, hence at least $4/3$ times the target. The first digit uses $-D_{N-1}$, with even index. Its next term costs at least $3/2$ by `scalarD_even_window`. This includes $N=1$. No future digit is inserted.
4. **Even final length.** Unroll $G_0(vR)$ in the same way. Only the first digit, proper odd/odd splits, and $G_l(v)$ can enter below $7W/6$. The first gives $+b(R)A(v)^{H(l)}$ using the odd scalar window through just below $5H(l)/4$. At an odd split after $h$ digits, set $m=W(v)H(h)$ and $H(l-h)=2q$ with $q$ a power of three. The response at the split agrees with $-b(R)A(v)^{H(h)}$ below $4m/3$ by step 3. Both have order at least $m$. Factoring the difference of squares yields agreement below $7m/3$. Frobenius gives agreement below $7mq/3=7W/6$. The split contributes $-R_{h+1}A(v)^{H(l)}$. Their sum with the first term gives the multiplier.
5. **Term from the preceding run.** By step 2 only the indicated even/even pair remains. Expand $G_l(uS0)$ once through the zero. Its shifted term $G_{l+1}(uS)$ has odd total length $|S|+1+l$. Apply step 3 at weight $9W/8$. The resulting error begins at or above $(4/3)(9/8)W=3W/2$, leaving exactly $E$. The zero correction is also outside the window.

All products of reduced approximations in step 4 concern actual field polynomials at index zero. For substitutions into rational scalar polynomials use `zeroLift` and the integral substitution theorem. An arbitrary product of rational ghost agreements would require extra denominator control.

## From the polynomial to the test

Process the runs in order and include the actual intervening zeros. Let $c_i$ be the 05.3 coefficient after run $i$. Store $e_i$ only as an auxiliary residue, unrelated to the second order $e(w)$. When $c_i=0$, it records the coefficient at $9W_i/8$, taken as zero if the exponent is nonintegral. When $c_i\ne0$ set $e_i=0$ by convention. Start at $(c_0,e_0)=(-1,0)$.

For run $R_i$ set $c_i=\mu_i c_{i-1}^2$. If $c_i=0$ use
$$
 e_i=\mu_i e_{i-1}^2-
 \begin{cases}
 b(R_{i-1})c_{i-2}^2 & \text{if } R_{i-1},R_i\text{ form an eligible pair},\\
 0 & \text{otherwise}.
 \end{cases}
$$
Indeed if $c_{i-1}\ne0$ and $c_i=0$, the entire first polynomial term vanishes because $\mu_i=0$. Otherwise the induction bound on the cancelled prefix places its power at or above $9W_i/8$. A strictly later order remains strictly later after powering. The crossing term also starts no earlier than that boundary by 05.3. At equality every positive run exponent is even, so the coefficient is squared in $\mathbb F_3$. This proves the lower bound and the displayed fold simultaneously.

Let $C$ be the first cancelled run. The only possible new crossing terms at the boundary are the pair ending at $C$ and the pair starting there. Later pairs use an already cancelled prefix. With both neighbors eligible and the next run $R$ uncancelled, the combined residue at $R$ is $\mu(R)-b(C)$. A second cancellation kills the propagated residue and must be the right neighbor to get a fresh term. A third kills it permanently. This proves the table.

### A stronger exclusion away from the two opposite signs

If $9W/8<d<7W/6$, there must be exactly one cancelled run with **both** neighbors eligible and $\mu(R)=b(C)$. To see this, apply the polynomial formula at the first cancellation and its successor. A lone contribution at the boundary has nonzero coefficient. With neither contribution present the window is zero. Any later crossing term from a cancelled prefix costs at least $(9/8)^2 W>7W/6$. A later cancelled run kills the main term, and an uncancelled run propagates an existing lower bound by powering. Thus only the two opposed contributions can leave a response in the open interval. The condition is necessary. The example of order 76 lies above that interval.

In particular, without an eligible pair any cancelled word satisfies $6d\ge7W$. This strengthens the original strict inequality under that hypothesis.

## Checks

The [checker](run_boundary.py) implements the table and the signed fold separately. The order stream comes from integer Witt ghosts. The polynomial check uses the separate Python ghost recursion and compares every coefficient at $6i<7W$, including all intervening zeros. Its cutoff cannot determine the first order beyond the window.

| Outcome through length 12, including leading zeros | Words |
|---|---:|
| $d=W$ | 473,785 |
| $8d=9W$, one cancelled run with one eligible neighbor | 55,888 |
| $8d=9W$, two cancelled runs | 22,480 |
| $8d=9W$, two contributions reinforce | 1,404 |
| Opposite contributions at the boundary | 1,404 |
| All other words above the boundary | 242,200 |
| Total | 797,161 |

Of the 1,404 opposed cases, 224 landed strictly between the bounds. For instance `001201212021` has $W=192$ and $216<218<224$. The polynomial comparison was checked through length eight (9,841 words) and separately on the opposed cases in the larger stream. The samples overlap.

The [follow-up](opposed.md) derives the next degree for all 1,404 opposed cases and proves the [arbitrary-length criterion](../lean/STATUS.md#milestone-055-results).

From the repository root, with assertions enabled, run

~~~sh
python3 exploration/run_boundary.py
g++ -O3 -std=c++17 exploration/power_tree.cpp -lgmp -o /tmp/power_tree
/tmp/power_tree 12 7 > /tmp/powers12
python3 exploration/run_boundary.py --stream /tmp/powers12 --window-depth 8
~~~
