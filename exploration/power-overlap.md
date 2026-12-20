# When two internal powers cancel

[Third contribution](third-term.md) · [Scalar tripling](tripling.md) · [Internal powers](internal-powers.md) · [Reproduction script](power_overlap.py) · [06.1 handoff](06-1.md)

**Research calculation awaiting review, outside the Lean audit.** The second scalar power at 27 comes from the tripling discrepancy itself. Across two different positions we can isolate a pair of discrepancies that cancel at both $M$ and $5M/3$, leaving $+t^{2M}$. Complete digit contributions can also cancel, as they do at 729 for the prefix `01`. Each of these statements uses a different sum.

## 1. One digit, two descriptions

Use the [normalized recurrence](residuals.md). For a ternary interior word $w=x_1\ldots x_n$ take $x_0=1$, $U_0=t$, and $U_i=A(x_1\ldots x_{i-1})$ for $i>0$. Use integral lifts with zero constant term and represent digit 2 by $-1$. Write
$$
P_r(t)=t^{3^r}/3^r,\quad F_r(b,Z)=P_r(b+Z)-P_r(b),\quad D_r=F_{r+1}-F_r.
$$
Then
$$
 A(w)\equiv P_{n+1}(t)-P_n(t)-\sum_{i=0}^n D_{n-i}(x_i,U_i).
$$
All comparisons are coefficientwise modulo the additive subgroup $3\mathbb Z_{(3)}$. Keep rational denominators until the indicated sum is formed. The minus sign in front of each digit matters.

For $\Delta_j(b,Z)=D_{j+2}(b,Z)-D_j(b,Z^3)$, telescoping gives the exact identity
$$
 D_{2s}(b,Z)=D_0(b,Z^{3^s})+
 \sum_{h=0}^{s-1}\Delta_{2h}(b,Z^{3^{s-1-h}}).
$$
At degree $3^{s+1}$ for a unit $b$ and $s\ge2$, the respective contributions to **positive** $D_{2s}$ are

| Term after substitution | Representative | Reason |
|---|---:|---|
| $D_0$ | $+1/3$ | Cubic coefficient |
| $\Delta_0$ | $-1/3$ | $D_2$ vanishes at 9 modulo the comparison subgroup |
| $\Delta_2$ | $-1$ | $D_4$ contributes at 27 while $D_2$ skips 9 |
| Every $\Delta_{2h}$ for $h\ge2$ | $0$ | Both even rows have second coefficient $-1$ at the aligned degrees |

These evaluations follow from the [05.2 scalar estimates](scalar-bounds.md). The fractions cancel. The second scalar term in the carry is exactly the $+1$ supplied by $-\Delta_2$ and its cubic substitutions. Counting these twice would introduce a spurious contribution. This is a statement at a scalar exponent, prior to mixing terms by substitution.

## 2. Two positions, two cancellations

Let $n=2k-2$, $M=3^k$. Suppose the first nonzero interior digit is $x_g=b$ with $g\ge1$ and $k\ge2g+3$. Write $Y=U_g=A(0^{g-1})$. Select the following two **entire summands** from the telescoping expansions at positions 0 and $g$ respectively.
$$
 I=-\Delta_2(1,t^{3^{k-3}}),\qquad
 J=-\Delta_{3g+2}(b,Y^{3^{k-2g-3}}).
$$
For any row $r$ the expansion contains $\Delta_j(b,Z^{3^{(r-j-2)/2}})$ whenever $0\le j\le r-2$ has the parity of $r$. Use $r=2k-2$ and $r=2k-2-g$ to see why both terms occur. The second term first appears with no cubic substitution at $k=2g+3$.

**Claim.** For either sign and every remaining suffix, through degree $2M$ inclusive,
$$
 \boxed{I+J\equiv t^{2M}.}
$$

| Initial zeros | First target $M$ | Also cancels at | Pair first survives at |
|---:|---:|---:|---:|
| 0 | 243 | 405 | 486 |
| 1 | 2,187 | 3,645 | 4,374 |
| 2 | 19,683 | 32,805 | 39,366 |

The same pattern holds for every larger $k$ at fixed $g$ by scaling the displayed degrees by three per step. These are degrees in the selected pair. Other contributions to the word can start much earlier.

### Scalar precision needed for the claim

Direct binomial expansion through degree 54 gives
$$
 -\Delta_2(1,Z)\equiv Z^{27}+Z^{45}+Z^{54}.
$$
For $g\ge1$ put $q=9^g$, $j=3g+2$, $N=3^j$ and $a=2g$. Then through degree $54q$ inclusive,
$$
 -\Delta_j(b,Z)\equiv Z^{27q}+Z^{45q}.
$$
Here is a derivation of this longer window. Since $18q\le N$, the [product comparison](tripling.md#1-a-product-identity-that-removes-the-linear-term) applies through $54q$. Degrees prime to three are negligible. At $3l$ with $l\le18q$ use $Q_N(l)=\prod_{1\le i<l}(1-N/i)$. Stripping the multiples of three from the upper products gives
$$
 [Z^{3l}]\Delta_j\equiv\frac{(-b)^{l-1}}{3l}
 (Q_{9N}(l)-4Q_{3N}(l)+3Q_N(l)).
$$
The constant and linear terms cancel. The coefficient of each elementary symmetric sum of order $t\ge2$ after extracting $(-N)^t/l$ is $3^{2t-1}-4\cdot3^{t-1}+1$. For $t\ge3$ the divisor $l$ and three distinct product indices have total valuation at most $4a+6<3j$. Only $9q,18q$ reach valuation $a+2$. Further factors $N/i$ are integral at three. Thus only the quadratic part remains,
$$
 (-b)^{l-1}\frac{16N^2}{l}\sum_{1\le i<h<l}\frac1{ih}.
$$
Since $N^2=81q^3$, if any of $i,h,l$ is not divisible by $q$, their total valuation is at most $(a-1)+2(a+2)=3a+3$. Such a term is negligible. Dividing all three indices by $q$ gives the finite sum for $l=qv$,
$$
 (-b)^{v-1}\frac{16\cdot81}{v}\sum_{1\le i<h<v}\frac1{ih},\qquad 1\le v\le18.
$$
Exact rational arithmetic gives $-1$ at $v=9,15$ and zero elsewhere modulo the comparison subgroup. Both surviving indices are odd. The script checks these 18 sums and independently computes the scalar binomials for $g=0,\ldots,4$.

### Substitution and signs

For all $g\ge1$, $Y=-t-t^2+O(t^3)$ over $\mathbb F_3$. In the ghost equation at coordinate $g$, the earlier positive coordinates have zero constant term and occur at powers at least three. The linear and quadratic coefficients therefore come from $-(1+t)^{3^g}/3^g$, giving $-1$ and $-(3^g-1)/2\equiv-1$.

After substituting in the two windows, all surviving scalar coefficients are integral at three, so Frobenius applies. Through $2M$ we have
$$
 \begin{aligned}
 I&\equiv t^M+t^{5M/3}+t^{2M},\\
 J&\equiv Y^M+Y^{5M/3}\\
  &\equiv -t^M-t^{2M}-t^{5M/3}-5t^{2M}.
 \end{aligned}
$$
Indeed $Y^{5M/3}=(Y^{M/3})^5$. One quadratic choice among the five factors gives the coefficient $-5$. The two earlier degrees cancel and $1-1-5\equiv1$ at $2M$.

## 3. What the whole digit contributes

Fix the prefix and let
$$
 S_i(k)=-[t^{3^k}]D_{2k-2-i}(x_i,U_i).
$$
For $k\ge3$, $S_0(k)\equiv1$. At $k=5$ and prefix 1 the pair in section 2 cancels at 243, yet $S_1(5)\equiv0$. Thus the two complete positions together contribute $+1$ at 243.

For prefix `01`, the complete positions behave differently. The intervening zero digit contributes nothing at these degrees because $D_{n-1}(0,U_1)$ begins in degree $3^{n-1}>3^k$. The two pure $P$ terms also start later.

| $k$ | Length | Target | $S_0$ | $S_2$ | Combined prefix |
|---:|---:|---:|---:|---:|---:|
| 5 | 8 | 243 | $1$ | $-2/3$ | $1/3$ |
| 6 | 10 | 729 | $1$ | $-1$ | $0$ |
| 7 | 12 | 2,187 | $1$ | $1$ | $-1$ |

The middle row holds for all $3^8=6,561$ completions. It arises **before** the pair in section 2 becomes available for $g=2$. It is a cancellation of full contributions at a single coefficient.

For a direct check use the lift $Y=-t-t^2-t^4-t^5-t^7-t^8$ of $A(0)$ and put $c_N(m)=[t^m](1+Y)^N$. Integer powering gives
$$
 \begin{aligned}
 3c_{6561}(729)-c_{19683}(729)&\equiv -19683\pmod{59049},\\
 3c_{59049}(2187)-c_{177147}(2187)&\equiv 177147\pmod{531441}.
 \end{aligned}
$$
Divide by 19,683 and 177,147 respectively to get the two signed residues. The script computes exact powers using $fy'=Nf'y$ for $y=f^N$.

### When a fixed position stops changing

For the first unit at $g$, lift stability allows replacing $Y(t^3)$ with $Y(t)^3$ inside $D_j$. Hence for $j=2k-2-g$,
$$
 S_g(k+1)-S_g(k)\equiv-[t^{3^{k+1}}]\Delta_j(b,Y(t)).
$$
Using the [06.1 first-disagreement law](tripling.md), the increments ending at $k+1=2g+2,2g+3$ are respectively $-1/3,-1$. The lower indices are $3g,3g+2$ and the leading coefficient of $Y$ is $-1$. Thereafter the position stays constant. Indeed $L_{j+2}\ge3L_j$ with strict inequality at $j\equiv2\pmod3$, while the target only triples. The scalar law is now verified in 06.1. Its use here for all indices is a paper argument. The three finite rows above were computed independently.

## 4. What actually survives in the word

The examples use the full ghost recurrence. In each triple the same internal cancellation admits all three final coefficients.

| Word | $d$ | Target | Final coefficient |
|---|---:|---:|---:|
| `10000000` | 2 | 243 | 0 |
| `10000001` | 4 | 243 | +1 |
| `10000010` | 4 | 243 | −1 |
| `0100000000` | 2 | 729 | −1 |
| `0100000002` | 4 | 729 | 0 |
| `0100000011` | 10 | 729 | +1 |

In the depth-12 traversal, the **disjoint** sets satisfying section 2 give the following final coefficients. All 516,132 words had $d<M$.

| Length | $g$ | $M$ | Zero | +1 | −1 | Max $d$ |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | 1 | 243 | 1,448 | 1,424 | 1,502 | 145 |
| 10 | 1 | 729 | 13,126 | 13,246 | 12,994 | 433 |
| 12 | 1 | 2,187 | 118,117 | 118,111 | 118,066 | 1,297 |
| 12 | 2 | 2,187 | 39,335 | 39,053 | 39,710 | 486 |

For the separate prefix `01` test the final counts $(0,+1,-1)$ are $(2172,2226,2163)$ at 729 and $(19745,19406,19898)$ at 2,187. The latter is a subset of the last row. Do not add it to the total.

The paired cancellation explains the disappearance of selected contributions. A proof excluding $d=3^k$ must also control the other terms or exhibit an earlier nonzero coefficient. The full-word displacement seen here remains a finite observation.

## Reproduce

From the repository root, run the script alone for scalar, pair, complete-position and six individual word checks. Add the tree for population counts.

~~~sh
python3 exploration/power_overlap.py
g++ -O3 -std=c++17 exploration/power_tree.cpp -lgmp -o /tmp/witt-power-tree
/tmp/witt-power-tree 12 7 > /tmp/witt-powers12.txt
python3 exploration/power_overlap.py --tree /tmp/witt-powers12.txt
~~~
