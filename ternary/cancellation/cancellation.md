# Ternary Witt carries and the spacing of cancellations

[Milestone 06.1](../../lean/STATUS.md#milestone-061-results) verifies the scalar tripling lemma, carry rows and four-state induction below for arbitrary ternary words. [Milestone 06.2](../../lean/STATUS.md#milestone-062-results) proves unconditional separation and verifies the table, first returns and counts in R. Any nonzero final digit gives R. The reproducible calculations are independent evidence.

## The result

Read an interior word $w$ from low to high, with $2=-1$. Work over $\mathbb F_3[t]$ with formal $t$. Let $A=U(w)$ be the last-coordinate change in $(1,w,0)+[t]$. Write
$$
 B=U(w0)-U(w),\qquad d=\operatorname{ord} A,\qquad e=\operatorname{ord} B .
$$
A **tie** means $e=2d$. At a tie the **cancelling digit** is $b=[t^{2d}]B$. Reading it gives $d'=d(wb)>2d$. The other nonzero digit gives $2d$.

1. After taking the cancelling digit, $e'<2d'$ for **every** interior word. Consecutive cancellations are impossible.
2. If the tied word ends in a nonzero digit then $e'=3d$ for either nonzero choice. Either further nonzero digit gives order $3d$.
3. Starting at a tie in R (in particular, one ending in a nonzero digit) and continuing with nonzero digits, the next tie is exactly four positions later if one cancels and two positions later if one declines. This counts digits appended to the original tied word. The intervening choices can be arbitrary nonzero digits.

For example, $1$ has $(d,e)=(2,4)$. Taking 1 gives $11$ with $(5,6)$, then $111$ has $d=6$ and $e>12$, $1111$ has $(12,18)$, and $11111$ has $(18,36)$. The next cancelling digit is 2. Taking 2 initially gives $12$ with $(4,6)$ and then $121$ with $(6,12)$. A zero can change the spacing. Starting at $1201$, the digit 1 raises the order from 8 to 18, and appending 02 gives another tie at $1201102$, of order 36. Cancelling with 1 gives 76.

## Classification

The ghost recurrence gives the exact identity
$$
 U(wb)=B-bA^2\quad(b=1,2).
$$
Indeed the difference from the zero branch is $-A-bA^2$. The square of the leading coefficient is 1. Thus a tie is equivalent to unequal orders for the two nonzero children. The higher child identifies the cancelling digit. The script classify.py decides any word by computing $A$ with doubling precision and testing $B$ only through $2d$. Termination follows also from the top term $-t^{3^n-1}$ in the response at index $n\ge1$. In the integral ghost recurrence the first coordinate supplies this term, and each intervening response has degree at most $3^i-1$ before raising to the power $3^{n-i}$.

For an explicit rule by runs, first handle words ending in zero, or the empty word, with the row test below. Otherwise read through the first digit of the final nonzero run. Calculate the category of $e/d$ there, then use this table for all remaining digits of the run.

| Current category | Category after any nonzero digit |
|---|---|
| below $3/2$ | above $2$ |
| $3/2$ | $2$ |
| strictly between $3/2$ and $2$ | strictly between $3/2$ and $2$ |
| $2$ | below $3/2$ on cancellation, $3/2$ otherwise |
| above $2$ | $3/2$ |

Here is how to propagate the cancelling digit without further series calculations. At a step from $3/2$ to $2$ it is the leading coefficient of the old $A$. In a step from above $2$ to $3/2$ the new $A$ has leading coefficient minus the appended digit. At a tie with cancelling digit $b$, declining it makes the new leading coefficient $-b$. These rules suffice because the step from below $3/2$ goes to above $2$, where no sign is required. The middle interval stays there indefinitely.

If all *completed earlier* runs are free of leading cancellation as defined in run-law.md, the final run has an even simpler test. An even length never gives a tie. At odd length $2s+1$, compute
$$
 c=r_1-r_2-r_4-\cdots-r_{2s}\pmod 3.
$$
There is a tie exactly when $c\ne0$, with cancelling digit $c$. This follows from the run law by comparing both extensions. For even length the extensions are both odd. Earlier cancellations matter. The words $1101$ and $11001$ both have order 10 and final run 1. Their change orders are 18 and 20. Only the latter is tied.

## Carry rows for the general proof

Use the unscaled rational residuals
$$
 F_r(b,z)=((b+z)^{3^r}-b^{3^r})/3^r,\qquad
 R_j=t^{3^{n+j}}/3^{n+j}-\sum_{i<n}F_{n+j-i}(X_i,U_i).
$$
Index $n$ is the next coordinate. The $X_i$ are input digits lifted to $0,\pm1$ and $U_i$ lift the corresponding responses, preserving zeros. Set $a_0=R_0$, $a_j=R_j-R_{j-1}$ for $j>0$. Compare rational coefficients modulo the additive subgroup $3\mathbb Z_{(3)}$, so fractions with negative valuation must be kept. All substitutions below use integral lifts. We never multiply arbitrary residue classes of fractions.

Let $f_{b,0}=F_1(b,z)-z$ and $f_{b,j}=F_{j+1}(b,z)-F_j(b,z)$ for $j>0$. The initial rows are $f_{0,j}(t)-f_{1,j}(t)$. Direct subtraction gives
$$
 A=a_0\bmod 3,\qquad a'_j=a_{j+1}-f_{b,j}(A).
$$
Changing a lift by a multiple of 3 leaves the result unchanged by the binomial theorem. The first row is integral. Also $B=a_1-A^3/3$ modulo 3, so comparing $e$ with $2d$ or $3d/2$ is equivalent to comparing the order of $a_1$ with the same threshold.

Use normalized orders
$$
 X_k^*=\operatorname{ord}(a_{2k})/3^k,\qquad
 Y_k^*=\operatorname{ord}(a_{2k+1})/3^k .
$$
In the rest of this proof write $X_k,Y_k$ for these orders, $x=X_0=d$, $y=Y_0$. The order of zero is infinity. A row family called aligned at $v$ has constant normalized order $v$ and a common unit leading coefficient. In the absence of correction terms, the new even and odd orders are $Y_k$ and $3X_{k+1}$. The following table gives the orders of the corrections to combine with them. At equality add the actual leading coefficients.

| Digit | Even correction | Odd correction |
|---|---|---|
| $b=\pm1$ | $2x$, coefficient $-b$ | $4x$, coefficient $b$ |
| $0$ | $x$ at $k=0$, $3^kx$ at $k\ge1$ | $3^{k+1}x$ |

The unit entries follow from the coefficient estimate in run-law.md. We also use that through normalized degree $8x/3$ the even correction for a unit consists solely of $-bA^{2\cdot3^k}$ modulo 3. For $k=0$ the omitted cubic starts at $3x$. For $k\ge1$ the even-index proof there works unchanged up to $(8/3)3^k$ in the argument, since the only exponent $l$ with both $\lfloor\log_3(l-1)\rfloor$ and $v_3(l)$ equal to $k$ is $2\cdot3^k$.

## Four cases that cover all words

We will verify the following properties simultaneously with an extra degree of agreement between rows specified below.

* **R** holds after each nonzero digit. If $x\le 2y/3$, the even family is aligned at $x$. Otherwise all $X_k>2y/3$. If $y\le 2x$, the odd family is aligned at $y$. Otherwise all $Y_k>2x$.
* **C** has $X_k>4x/3$ for $k\ge1$ and $Y_k>8x/3$ for $k\ge0$.
* **E** has the positive even family ($k\ge1$) aligned at $h$, and all $Y_k>2h$. No relation between $x$ and $h$ is required.
* **O** has $x>h$, all $X_k>2h$ for $k\ge1$, and the odd family aligned at $3h$. When $x=3h/2$, the odd rows must also agree under tripling exponents through normalized degree $4h$, including the pair starting at $k=0$.

Here the empty word starts in C by the initial row formula. We first prove the leading-order assertions, using the extra agreement at the one indicated step.

### Nonzero digit

**From R.** If $y\ge2x$, the new odd family is aligned at $3x$. The new even family is aligned at $2x$ or is everywhere strictly above it when the leading term cancels. This is R. If $y<2x$, the new even family is aligned at $y$. When $x\le2y/3$ the new odd family is aligned at $3x$, and otherwise it is everywhere above $2y$. This proves R and the classification table, since near these thresholds $y$ and $e$ give the same comparisons.

**From C.** The corrections dominate in both families, giving alignment at $2x,4x$ and hence R.

**From E.** If $x\ge h$, the odd family becomes aligned at $3h$ and every new even order is at least $2h$, strictly above it for $x>h$. At $x=h$ all new even orders equal $2h$ with the same sign. If $x<h$, the even family becomes aligned at $2x$. The odd family compares $3h$ to $4x$, so is aligned at the smaller or cancels in every row at equality. These alternatives all give R.

**From O.** If $x<3h/2$, both corrections dominate, giving $2x,4x$. If $x>3h/2$, the even family becomes aligned at $3h$ and all odd orders are above $6h$. At $x=3h/2$, the odd family becomes aligned at $6h$. The even family compares the old odd rows to the even correction at $3h$. Through normalized degree $4h=8x/3$ both terms agree across scales under tripling of exponents. For the correction this uses the even estimate above and Frobenius over the field. Thus the new even family is either aligned at some value at most $4h$ or everywhere above $4h$, as required for R. Coefficients in this range after subtraction are integral modulo 3 because the row at $k=0$ is integral and all others agree with it in the stated range.

### Zero digit

* From R with $y\ge3x/2$, the new first order remains $x$. Higher even orders are at least $3x/2$ and odd orders at least $3x$. This gives C. For $y<3x/2$ the new positive even family is aligned at $h=y$ and all new odd orders exceed $2h$. This gives E even if the first order changes.
* From C, zero preserves C and the first order.
* From E with $x\le h$, zero gives C with the same first order. For $x>h$ the new first order exceeds $h$, the odd family is aligned at $3h$, and the higher even orders exceed $2h$. This gives O. If the new first order equals $3h/2$, the old one must also equal $3h/2$ since $Y_0>2h$. The odd correction then starts at or above $9h/2$. The extra agreement through $4h$ follows from the old positive even rows through $4h/3$, proved just below.
* From O with $x\le2h$, zero preserves the first order and gives C since the new positive even orders equal $3h$ and the odd orders are at least $3x$. With $x>2h$ it gives E with new parameter $3h$, because the new positive even orders are aligned there and the odd orders exceed $6h$.

### Why the extra agreement propagates

To agree through normalized degree $q$ at index $k$ means that the row at $k+1$ equals the row at $k$ evaluated at $t^3$, modulo $3\mathbb Z_{(3)}$ through actual degree $3^{k+1}q$. This compares rows of the same parity. Write $\lambda=4/3$. Maintain the following agreement bounds with parameters $m,n$ local to this table.

| Case | $m$ | $n$ | First even comparison | Even bound at $k$ | Odd bound at $k\ge1$ |
|---|---:|---:|---:|---:|---:|
| R | $\min(x,2y/3)$ | $\min(y,2x)$ | 2 | $m\lambda^{k-1}$ | $n\lambda^k$ |
| C | $x$ | $2x$ | 1 | $m\lambda^k$ | $n\lambda^k$ |
| E | $h$ | $2h$ | 1 | $m\lambda^k$ | $n\lambda^k$ |
| O | $2h$ | $4h$ | 2 | $m\lambda^{k-1}$ | $n\lambda^k$ |

In particular E has the required positive even agreement through $4h/3$ at all $k\ge1$. Its transition into O at the special first order gives the additional odd comparison at $k=0$ as described above.

For the shifted part of each transition the necessary inequalities are $m'\le n$ and $n'\le3m$ out of R or O, or $m'\le n$ and $n'\le4m$ out of C or E. Indeed even rows come from the old odd rows at the same $k$, and odd rows come from old evens at $k+1$ with a factor 3 in normalized degree. To make the inequalities explicit, here are upper bounds for $(m',n')$ from the transitions. The parameter on the right is always from the old state.

| Old case | Reading a unit | Reading zero |
|---|---|---|
| R | $(n,3m)$ | $(x,2x)$ if $y\ge3x/2$, else $(y,2y)$ |
| C | $(2x,4x)$ | $(x,2x)$ |
| E | $(2h,4h)$ | $(x,2x)$ for $x\le h$, else $(2h,4h)$ |
| O | $(4h,6h)$ | $(x,2x)$ for $x\le2h$, else $(3h,6h)$ |

For example in O the equality $x=3h/2$ can give an arbitrarily high first order as far as the leading comparison is concerned, but $y'=6h$ still forces $m'\le4h$. This is why the bounds use minima.

For the correction part, every new R or O has $m'\le8x/3$, and every new C or E has $m'\le3x/2$. In all cases $n'\le4x$. These follow from the same transitions, using $x>h$ in E when entering O and $x>2h$ in O when entering E. For a unit the needed normalized comparison bounds are thus at most $2(4/3)^k x$ for even $k$-indexed pairs with $k\ge2$ and $4(4/3)^kx$ for odd pairs with $k\ge1$. In terms of the lower row index $j=2k$ or $2k+1$, this asks for $f_{b,j+2}(A)$ and $f_{b,j}(A)(t^3)$ to agree through actual degree $3\cdot 2^{j+1}x$. This is the lemma below. For a zero, $3^j>2^{j+1}$ for $j\ge3$, so both terms vanish in that range. The remaining $j=2$ comparison for a zero requires only normalized degree $2x$, below its first normalized order $3x$. The initial rows obey the same bounds with $x=1$ by the lemma and the direct $j=2$ check. For that initial unit comparison, through degree 12 in the higher row both terms vanish because the first degree there is 18.

This proves the simultaneous induction.

### Tripling lemma

For $j\ge3$ and a unit $b$, one has
$$
 f_{b,j+2}(z)\equiv f_{b,j}(z^3)
 \quad\text{through degree }3\cdot 2^{j+1}.
$$
For the coefficient at $l$ in $F_j$ use the product formula from run-law.md. Put $H_s^{(1)}=\sum_{i=1}^s1/i$. In $f_{b,j}$, through $l\le N=2^{j+1}$ only the linear part of the product difference is needed. The coefficient is congruent to
$$
 b^{3^j-l}(-1)^{l-1}\frac{-2\cdot3^j}{l} H_{l-1}^{(1)} .
$$
To justify this, put $a=\lfloor\log_3 N\rfloor$. Two distinct denominators $i_1,i_2<l$ and the denominator $l$ have total 3-adic valuation at most $3a$. If $N<2\cdot3^a$ the bound improves to $3a-2$ since at most one of three distinct integers reaches valuation $a$. Subtracting this bound from $2j$ gives at least 1. Indeed for $3\le j\le15$ the only cases with $2j-3a<1$ are $3,4,6,7,9,12,15$, each with the improved bound and $2j-3a\ge-1$. For $16,17,18$ the crude bound works and advancing by 3 preserves it since $8<9$. Any remaining factors have nonnegative valuation. At $j+2$ with cutoff $3N$ the same estimate improves by 1. Thus all terms of degree at least two in the product factors may be discarded at both levels.

At the higher level, terms with $3\nmid l$ vanish since the harmonic denominator costs at most $a+1$. For $l=3s$ the signs agree and
$H_{3s-1}^{(1)}=H_{s-1}^{(1)}/3+z_0$ with $z_0$ 3-integral. The $z_0$ contribution vanishes because $j+1>v_3(s)$. The remaining coefficient is the old one at $s$. This proves the lemma. Upon substituting an integral lift of $A$, replace $A(t)^3$ by $A(t^3)$ inside $f_{b,j}$ using lift invariance, since they agree modulo 3. The cutoff is multiplied by $x$.

## Conclusion for every word

At a tie the raw order $y$ equals $2x$. Let $b$ be the cancelling digit, so $x'>2x$.

* In R the new odd order is $3x$.
* C cannot tie.
* In E a tie forces $x>h$ and the new odd order is $3h<3x$.
* In O a tie forces $x=3h/2$ and the new odd order is $6h=4x$.

Thus in all cases $y'\le4x<2x'$, which also gives $e'=y'$. This proves the exclusion even for hypothetical ties ending in zero. The proof does not assert that every auxiliary case is attained. After a nonzero digit the state is always R, so the table proves the stronger spacing statement within a run. Repeated cancellations are unbounded in total, by taking the indicated cancelling digit at each tie and filling the next three positions with any units.

## Reproducing the checks

For a long final run, run.py reads that run using the five categories after computing its first state. The separate verify.py checks the table against 1,456 nonzero extensions of words of length one through six ending in nonzero digits. Run from the extracted directory with Python 3 and, for the larger check, GNU C++17. The Python calculation uses the original integral Witt ghost recurrence. Supply words as arguments, preserving any leading zeros. A dash in the final column means neither unit cancels. A strict bound on $e$ suffices for the decision.

~~~sh
python3 classify.py
python3 classify.py 1201 12011 1201102 12011021
python3 run.py 1101 11001 11111
python3 verify.py
g++ -std=c++17 -O3 scan.cpp -o scan
./scan
~~~

The C++ calculation visits all 797,161 words of lengths 0 through 12. It tests the 577,409 words with $d\le243$, so degree $3d$ is available. All 181,328 ties had second positive row order $3d$. Since the correction to row 1 on a unit begins at $4d$, this checks the stronger reset in that sample. It does not prove all ties have that reset. The code uses degrees through 729, multiplying rows by 729 modulo 2187. Normalized binomial coefficients have denominator dividing their degree, so the scale suffices. The product formula stabilizes from index 13 since $3^{13}/i$ is divisible by $3^7$ for $1\le i\le729$, even before scaling the normalized coefficient. Thus rows from index 13 onward can be set to zero in this truncation. The calculation keeps all branches even when a first row vanishes through the cutoff.
