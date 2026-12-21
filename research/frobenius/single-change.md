# What happens if one of the ones changes?

[Astra review](astra-review.md) · [Signed correction](next-coefficients.md) · [Experiment](perturb_audit.py) · [Results](perturb-results.txt)

**Research proof awaiting review.** Fix $k\ge1$, $q=3^k$. Start at $1^{2k}2$, change one of its first $2k$ digits at position $h$ (counted from 1 in reading order) to 0 or 2, and keep the final 2. Write $s=t-1$ and $R=(B-A^3)(1+s)$.

Every single change breaks the $9q$ excess law. In fact $R$ and $B(1+s)$ have the same initial term, and the only possibilities are

| Change | Condition | Initial term |
|---|---|---|
| To 0 | Any position | $-s^{6q}$ |
| To 2 | $h$ odd | $-s^{4q}$ |
| To 2 | $h=2u$, $c\ne0$ | $c\,s^{16q/3}$ |
| To 2 | $h=2u$, $c=0$ | $-s^{6q}$ |

Here in $\mathbb F_3$,

$$
c=(u+1)^2\begin{cases}
-1&u=k,\\
1-k+u&u<k.
\end{cases}
$$

For example at $k=2$ the unchanged word 11112 has order 90. Replacing its first one by 2 gives 21112 of order 36, and replacing its second one by 2 gives 12112 of order 54. At $k=4$ the second-position replacement gives order 432 with positive sign. These tests concern the centered discrepancy. The order at the origin is a separate measurement.

## Centered recurrence with variable constants

Let $c_i$ be the balanced output digit at $s=0$ and $g_i$ the change in output coordinate $i$ from that value. Write $H(2a+1)=2\cdot3^a$ and $H(2a+2)=4\cdot3^a$. The [centered ghost argument](../../geometry/three-points.md#proof-at-the-fixed-point) works with each constant $-1$ replaced by its actual value:

$$
\tilde g_n\equiv D_{n-1}(1,s)-D_{n-1}(-1,s)
-\sum_{i=1}^{n-1}D_{n-i-1}(c_i,\tilde g_i).
$$

Here $D_j=F_{j+1}-F_j$ uses the divided binomial polynomials, and agreement means coefficientwise modulo $3\mathbb Z_{(3)}$ with supported integral lifts. At zero digit the exact expression is $D_j(0,Z)=Z^{3^{j+1}}/3^{j+1}-Z^{3^j}/3^j$.

Put $N=2k+2$. The carry stops at the changed digit, so both terminal constants vanish. We have $A=g_N$, $B=g_{N+1}-g_N$. In the formula for $B$, the last split at $N$ contributes $g_N-g_N^3/3$ before subtracting $g_N$. The linear part cancels. The divided cube will be beyond $6q$ in all cases by the bounds below. All references to $B$ below omit this last split.

When $h$ changes to zero, the output constant there is $+1$. All $c_i$ before $N$ are units, including the final $-1$. Thus $g_i$ has order at least $H(i)$ through $N$ by the ordinary split induction. In particular $o(A)\ge4q$. For $B$ all remaining splits have cost at least $8q$, while the direct term is $-s^{6q}$ to its first degree. This proves the first line, and in fact applies whenever all these output constants are units and the terminal carry has stopped.

## A change to 2

Now $c_h=0$ and all other constants before $N$ are units. Let $m=H(h)$. The coordinates through $h$ have the original all-ones variations, because a digit at its own position only adds a constant. The single zero gives

$$
g_{h+1}=g_h+O(s^{H(h+1)}).
$$

Indeed the zero split contributes $\tilde g_h-\tilde g_h^3/3$ and all other terms cost at least $H(h+1)$. We need the following starting values:

- For odd $h$, $g_{h+1}$ starts with $-s^m$.
- For $h=2u$, $g_{h+1}=(u+1)s^m+O(s^{7m/6})$.

For the even case, use $g_h=y_{u-1}$ and the second line of [Astra's equation (2)](https://github.com/berXpert/witt-carry-atlas/blob/1411f4b49dd91dd7f1f9003cd2ffaebeff2dc035/research/frobenius/astra/README.md). Each squared $x_i$ differs from its leading monomial only at relative degree at least $2\cdot3^i/3$ by the odd split estimate, and $x_0=-s^2$ exactly. After Frobenius scaling these corrections start no earlier than $7m/6$. The fourth powers in that formula start at $4m/3$. This also handles a vanishing boundary coefficient.

For $n=h+1+L$, $L\ge1$, use weight $W_L=mH(L)$. The direct term and every split before $h$ cost at least $H(n)$. The split at $h$ costs at least $3^Lm$ by the zero-digit formula. Later unit splits have cost at least $mH(a)H(L-a)$ for $1\le a<L$, with the initial split at $h+1$ costing at least $W_L$. This proves the lower bound $W_L$ by induction through $N$ and for $B$ at $N+1$. Indeed $3^L/H(L)\ge3/2$ and the remaining ratios are

| Position | $L$ odd | $L$ even |
|---|---:|---:|
| $h$ odd, $H(n)/W_L$ | $3/2$ | $3/2$ |
| $h$ even, $H(n)/W_L$ | $3/2$ | $9/8$ |

In particular $o(A)\ge8q/3$, so neither its cube nor the retained divided cube reaches degree $6q$.

For odd $h$ the last length $L=N-h$ at $B$ is odd. Only the split at $h+1$ can reach $W_L=4q$. Its scalar contributes $-c_{h+1}=-1$, and the incoming sign is raised to an even power.

For even $h$ the last length is even and $W_L=16q/3$. We must control the whole window **through** $9W_L/8=6q$.

1. At an intermediate odd length $a$ the split at $h+1$ supplies $-c_{h+1}g_{h+1}^{H(a)}$ strictly below $4W_a/3$. All later splits have cost at least $4W_a/3$, and preceding ones cost at least $3W_a/2$. The next scalar exponent is out of range by [05.2](../../exploration/scalar-bounds.md).
2. At the last even length the initial split contributes $c_{h+1}g_{h+1}^{H(L)}$. Only odd/odd splits can tie it. For odd $a$, $H(L-a)=2\cdot3^l$ for some $l$. The error from step 1 starts at least $W_a/3$ above the lower bound. Frobenius multiplies this gap by $3^l$ and squaring preserves at least that absolute gap. The result is at least $W_L/6$ above the final weight, strictly beyond $9W_L/8$. Each such split therefore contributes $-c_{h+1+a}g_{h+1}^{H(L)}$ through the endpoint. Here $H(a)H(L-a)=H(L)$ and the entering sign is raised to an even power. The next scalar terms have relative weight at least $5/4$, as do the terms beyond the first scalar of the initial split.
3. The omitted split at $N$ leaves exactly $k-u$ odd indices $a$ in step 2. Each corresponding constant is $+1$. The initial constant is $+1$ except at $u=k$ where it is $-1$. Keep the common factor $g_{h+1}^{H(L)}$ unexpanded. Its boundary coefficient is $(u+1)^2$, giving the signed coefficient $c$ in the table.
4. If the signed multiplier vanishes, the entire common factor cancels through $6q$. If $u+1=0$ in the field, the entire power starts at or above $7W_L/6$. Thus in either case with $c=0$, no split after $h$ survives through $6q$. Earlier splits cost at least $8q$ since $N+1$ is odd, and the zero split costs more than $6q$. The direct term contributes $-1$ at $6q$.

## Checks

After building [the driver](next-coefficients.md#reproduction), run

~~~sh
OMP_NUM_THREADS=2 python3 research/frobenius/perturb_audit.py /tmp/centered-audit
~~~

The [log](perturb-results.txt) covers 112 single changes through $k=7$. It checks the lower bound on $A$ and the order and sign of both $B$ and $B-A^3$. The classification makes no prediction for two changes or for a changed final digit.
