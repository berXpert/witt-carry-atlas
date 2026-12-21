# Period 18 and the exact starting level

**Milestone 10 research.** This is a proposed computer-assisted proof. Its hypotheses on the two Witt families are derived in the [common series note](common-series.md) and strengthened here by two finite polynomial identities. They await independent review and Lean verification. The deduction of the eventual period law from the three-step congruence is elementary. Computing the *least* starting level needs the sharper error analysis below.

[Follow-up on 3-adic continuity and the inverse map](adic.md). The eventual periods define a continuous limiting profile. The exact error at a fixed finite level obstructs continuous interpolation of the original values.

## Result

Take $v=E$ or $F$ from the seed 121. All series have coefficients in $\mathbb F_3$. The order $o$ is at $t=0$. The quantity compared across levels is the error **after** dividing out the common series. In the [notation of the companion note](common-series.md),

$$
 R_{v,k}=\frac{\widehat B^b}{\widehat A^a S^{54l v}},\qquad
 D_{v,k}=o(R_{v,k}-1),\qquad l=2^{k-1},\quad M=6\cdot2^k.
$$

In exponents use $v=1$ for E and $v=2$ for F. Use the unreduced exponents $a_E=18l-1$, $a_F=16l-2$, $b=9l$. The hats divide out both the order and the leading coefficient. The result is specific to these series and this choice of powers.

For $j\ge1$ write $s=2\cdot3^j$ and $q=3^{j+1}$. Set

$$
 W_{v,k}(s)=o(R_{v,k+s}-R_{v,k}).
$$

**For every such shift, the proposed law $W_{v,k}(s)=qD_{v,k}$ holds exactly when**

$$
 \boxed{L_{v,k}>qD_{v,k}},\qquad
 L_{v,k}=\begin{cases}
 27(M+12)&v=F,\ k\text{ even},\\
 18M&\text{otherwise}.
 \end{cases}
$$

At $k=1$, $D=216$. For $k\ge2$, $D_E=378$ when $k\equiv1\pmod3$ and $D_F=378$ when $k\equiv2\pmod3$. All other values are 324. The strict inequality matters. In fact

$$
 W_{v,k}(s)=\min(L_{v,k},qD_{v,k})
$$

except at $(v,k,j)=(F,4,1)$, where two degree-2916 terms cancel and the first difference is at **2970**.

The shift two ($j=0$) behaves differently. Its first difference is 216 for $k=1$ and 324 for every $k\ge2$. There is no starting level for the proposed multiplier 3. The coefficient of degree 324 in $R$ is $l(k-1)$ on E and $2l(k+1)$ on F, including zero for a raised level. Replacing $k$ by $k+2$ fixes $l$ modulo three and changes both coefficients.

### Exact cutoff without a search

Put $b_*=\lfloor\log_2(7q/2)\rfloor$. Then

$$
 k_{\min}(v,j)=
 \begin{cases}
 b_* & L_{v,b_*}>qD_{v,b_*},\\
 b_*+1&\text{otherwise}.
 \end{cases}
$$

To cover both families take the larger threshold. Indeed, for $k\ge b_*+1$, $L\ge108\cdot2^k>378q$. For $2\le k\le b_*-1$, $L\le162(7q/4+2)<324q$ since $q\ge9$. Level 1 always fails. Only one comparison remains. The [calculator](period.py) uses integer bit lengths.

| Shift | Ordinary difference | Raised difference | First E | First F | Both |
|---:|---:|---:|---:|---:|---:|
| 6 | 2,916 | 3,402 | 5 | 5 | 5 |
| 18 | 8,748 | 10,206 | 7 | 6 | 7 |
| 54 | 26,244 | 30,618 | 8 | 8 | 8 |
| 162 | 78,732 | 91,854 | 10 | 10 | 10 |
| 486 | 236,196 | 275,562 | 12 | 12 | 12 |
| 1,458 | 708,588 | 826,686 | 13 | 13 | 13 |

E can also start earlier. For example $j=20$ gives thresholds 35 for E and 36 for F. See the [first ten rows](thresholds.csv).

## Why powers of three control the returns

First use just the weaker three-step rule in [section 4](common-series.md). For any positive multiple $s$ of three, iteration gives $R_{k+s}\equiv R_k^{2^s}$ modulo $t^{N_k}$, where $N_k=\min(18M,27(12+M/2))$. The cutoffs only grow. For a unit $U=1+ct^D+\cdots$ with $c\ne0$,

$$
 o(U^n-1)=3^{v_3(n)}D.
$$

The prime-to-three part has nonzero linear coefficient, and cubing triples every degree. For $s=2\cdot3^j$, $v_3(2^s-1)=j+1$. Start from $4-1=3$ and cube $1+3^a u$ with $3\nmid u$ to raise its valuation by exactly one. Thus $o(R_k^{2^s}-R_k)=qD$. Already $N_k>qD$ is sufficient, but the earlier estimate does not decide the whole boundary.

### Least period of a truncated series

For each family and any integer precision $n>324$, the least eventual period modulo $t^n$ is

$$
 \min\{2\cdot3^j:j\ge1,\ 324\cdot3^{j+1}\ge n\}.
$$

In fact the zero positions of the coefficient at degree 324 force a multiple of three, and its sign change after three levels forces a multiple of six. For any fixed multiple $s$ of six, $v_3(2^s-1)=1+v_3(s)$ by the same argument, since a remaining prime-to-three power preserves the valuation. For sufficiently large $k$ the growing comparison window exceeds $n$, and the ordinary value 324 occurs infinitely often. This proves necessity and sufficiency. For $n\le324$ the eventual period is one. In particular **18 is the least eventual period for $2917\le n\le8748$**. The full series do not become periodic.

## Sharp error of the comparison

We now compare $R_{k+s}$ directly with $R_k^{2^s}$ for $s=2\cdot3^j$, $j\ge1$. We show that their first difference is at $L_{v,k}$. It suffices to work with unit quotients since multiplication by a unit of constant term 1 preserves the order and leading coefficient of a difference. In what follows $O(t^a)$ includes errors starting at $a$.

### Two extra weights

Use $x=x_k$, $H=H_k$, $X=X_k=\widehat x$, $K=K_k=\widehat H/X^8$. In the preceding scale $M/2$ the [weighted checker](weighted.py) now keeps weights through 38. With the same input variables, weights and ghost calculation as [sections 5–6](common-series.md), it gives, for $k\ge2$,

$$
\begin{aligned}
 x_{k+1}&=-x^2+x^3+O(t^{4M}),\\
 H_{k+1}&=x^8H+x^{16}-x^9H+O(t^{35M/2}),\\
 z_E&=x^{10}H+x^{18}+x^{11}H+x^{19}+O(t^{39M/2}).
\end{aligned}
$$

The last two checks compare the suffixes 1010110 and 1012220 at $Z_{k-1}$ through old weights 34 and 38. In particular the weight-33 error can be absorbed into the term with $H$, whose order is $8M-12$. No coefficient of weight 39 is required.

Put $p=-x=t^M X$, $u=t^{12}$, and $h=3M/2+12$. Since $M\ge24$, $h\le2M$. Normalizing gives

$$
 X_{k+1}/X^2=1+p+O(t^{2M}),\qquad
 K_{k+1}=\frac{(1+p)K-u}{(1+p)^8}+O(t^h)
       =K-u-p(K+u)+O(t^h).
$$

For the second identity divide the $H_{k+1}$ formula by its leading monomial and by $X^{16}$ before accounting for the new $X_{k+1}$. In the field, $1-8=-1$ and $8=-1$. Also $\widehat z_E/X^{18}=K-u+O(t^M)$, while $\widehat z_F/X^{16}=K^2+O(t^{2M+24})$.

Write $n=2^s$. Each subsequent scale is at least $2M$, so only the first step contributes its error strictly below $h$. The $s$ copies of $-u$ add to zero. Therefore

$$
 \frac{X_{k+s}}{X^n}=1+\frac n2 p+O(t^{2M}),\qquad
 \frac{K_{k+s}}{K}=1-p(1+u/K)+O(t^h).
$$

Here $n/2$ is an integer. These formulas also explain why an error at the starting level governs a comparison with a much longer word.

### Which error survives?

Let $P_{v,k}=(\widehat z_v^l/(X^{a_v}S^{lv}))^{54}$. From [section 3](common-series.md),

$$
 R_{v,k}/P_{v,k}=1+a_v s_v t^{18M}+O(t^{18M+1}),\qquad (s_E,s_F)=(-1,1).
$$

If $3\mid a_v$ the stronger lower bound on this error is $54M$. Indeed the denominator correction is then cubed at least once and the numerator correction starts no earlier than $9(12M+72)$. The divisibility condition holds precisely for F at even $k$.

* **E and odd-index F.** The normalized $z$ formulas and the two transport identities imply $P_{v,k+s}/P_{v,k}^n=1+O(t^{27M})$. Before the power 54 the two expressions agree below $M$, because the counter has returned and $l$ has become $nl$. The old terminal correction at $18M$ has nonzero coefficient and the new one is later. Thus the first difference is exactly at $18M$.
* **Even-index F.** To precision $54M$ we may replace $R_{F,k}$ by $B_k^{108}$, where $B_k=X_k(K_k/S)^l$ is a temporary unit distinct from the Witt response $B(w)$. The error in $\widehat z_F/X^{16}$ starts at $2M+24$, so powering pushes it beyond this precision. The two transport equations give

$$
 \frac{B_{k+s}}{B_k^n}
 =1+(n/2-nl)p-nl\,p u/K+O(t^h).
$$

For even $k$, $l=-1$ in the field. Hence $n/2-nl=0$ while $-nl=1$. The first disagreement is at $M+12$, which is strictly below $h$. The power $108=4\cdot27$ gives $27(M+12)<54M$. Its coefficient is $+1$.

At $k=1$ the order of $R_1-1$ is 216, earlier than any later level in the same family. This handles the initial index separately. For $k\ge2$, decomposing the difference as

$$
 (R_{k+s}-R_k^n)+(R_k^n-R_k)
$$

proves the minimum rule whenever the orders are distinct.

### The sole tie and the 54-degree rise

For $L=18M=108\cdot2^k$, equality with $qD$ is impossible by the exponent of two. For even-index F, $L=324(2^{k-1}+1)$ has exactly two factors of two, so equality forces $D=324$ and $2^{k-1}+1=3^{j+1}$. The case $k=2$ fails for $j\ge1$. For $k\ge4$ reduction modulo eight makes $j+1$ even. Factoring $3^{j+1}-1$ gives two powers of two differing by two, hence 2 and 4. This forces $k=4$, $j=1$.

Here $M=96$, $n=64$ and $h=156$. The seed formulas give $X_4/K_4=1+t^2+O(t^3)$ and $B_4=1-t^{12}+O(t^{13})$. Therefore

$$
 B_{10}/B_4^{64}=1+t^{108}+t^{110}+O(t^{111}),\quad
 B_4^{63}=1-t^{108}+O(t^{117}).
$$

The product has first correction $+t^{110}$. The power 108 moves it to $27\cdot110=2970$ with coefficient $+1$, well below $54M=5184$. In particular the tie fails the proposed equality too.

## Reproducible checks

Every order below refers to $R_{k+s}-R_k$. In the following table the later series is reconstructed as described below.

| Starting level | E, shift 6 | F, shift 6 | E, shift 18 | F, shift 18 |
|---:|---:|---:|---:|---:|
| 4 | 1,728 | **2,970** | 1,728 | 2,916 |
| 5 | 2,916 | 3,402 | 3,456 | 3,456 |
| 6 | 2,916 | 2,916 | 6,912 | **8,748** |
| 7 | 3,402 | 2,916 | **10,206** | **8,748** |

[verify_period.py](verify_period.py) computes the earlier full responses directly with integer ghosts, retaining 10,500 relative coefficients. Independently of those inputs it computes $X_9,Y_9$ by integer ghosts and propagates them using the **weaker** comparison of the common-series note. At level 9, $M=3072$, and 389 coefficients before the power 54 suffice, within the proposed precision $12+M/2=1548$. It uses $X_{9+r}=X_9^{2^r}$ and $K_{9+r}=K_9-rt^{12}$ at this precision, with one further subtraction for E. Cross multiplication compares the units without a division algorithm. This check does not invoke the sharpened error formula to compute either side. It does rely on the original prefix transport argument for the later words, including levels 22–25. It is not a direct ghost evaluation of those long words.

[Signed results](period-results.csv) include the comparison with the unrestricted target. The same verifier checks the threshold routine for $1\le j\le200$ against the order formula. This last test is an arithmetic regression only. Run from this directory with assertions enabled.

~~~sh
python3 weighted.py
python3 period.py | diff - thresholds.csv
g++ -std=c++17 -O3 ghost.cpp -lgmp -o /tmp/atlas-ghost
python3 verify_period.py --driver /tmp/atlas-ghost > /tmp/atlas-period.csv
diff -u period-results.csv /tmp/atlas-period.csv
~~~

For Lean, the valuation and least-period deductions can be proved first for abstract units satisfying the three-step rule. The sharp theorem needs the stronger weight comparisons, the signed terminal correction, the even-index F cancellation and the single tie computation. None of these steps changes the verified 09.1–09.2 statements.
