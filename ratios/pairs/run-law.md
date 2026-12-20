# When do the leading terms of a ternary Witt carry cancel?

This note concerns one formal perturbation over the prime field. All analytic statements below are independent of the finite computation. No priority or formal proof assistant verification is claimed.

## Setup

Let $x=(x_0,\ldots,x_{n-1})$ over $\mathbb F_3$ and let $[t]=(t,0,\dots,0)$. Use ordinary 3-typical Witt addition over $\mathbb F_3[t]$. Put $u_j=(x+[t])_j-x_j$ and call the least nonzero exponent of $u_{n-1}$ the order. Keep $t$ formal. The last coordinate cancels from its own response. We assume $n\ge2$ and $x_0\ne0$. If $x_0=0$, the coordinates above the first stay unchanged.

Read the interior word $x_1\cdots x_{n-2}$ in increasing coordinate order. A run is a maximal consecutive string of nonzero digits. For a run of length $l$ put

$$
H(2s+1)=2\cdot3^s,\qquad H(2s)=4\cdot3^{s-1}\quad(s\ge1\text{ for even lengths}),\qquad H(0)=1.
$$

Let $W$ be the product of these factors over all runs. The empty product is 1. For an even run $b_1\cdots b_{2s}$ call its leading term cancelled if

$$
b_1=b_2+b_4+\cdots+b_{2s}\quad\text{in }\mathbb F_3.
$$

## Run law

1. The order is at least $W$. It equals $W$ precisely when no even run cancels.
2. If the order exceeds $W$, it is at least $9W/8$. In the absence of two consecutive even runs separated by exactly one zero, the inequality is strict.
3. All $2^a3^b$ with $a\ge1$ and $b\ge0$ occur. Use a run of length $2b+1$ and $a-1$ singleton runs separated by zeros. In particular the ternary family $20\ldots0$ is always present.

For example the interiors 12 and 11 both give $W=4$. Only 11 cancels and its actual order is 5. The interiors 111 and 222 both give 6. Thus the order depends on placement and signs even for short words.

### Consequence for the powers

Suppose the order is $3^k$, $k\ge1$. At least one even run must cancel, since every nonempty product $W$ is even. For $m$ nonzero interior digits write $a$ for the number of odd runs plus twice the number of even runs. Then

$$
 W=2^a3^{(m-a)/2},\qquad a\equiv m\pmod2.
$$

At fixed $m$, increasing $a$ by 2 multiplies $W$ by $4/3$. In particular $m\ge2k$ is impossible, as $W\ge H(m)>3^k$. If $m=2k-1$, cancellation requires $a\ge3$. For $a\ge5$ we already have $W>3^k$. For $a=3$ with cancellation there is one even run and one odd run. Here $W=8\cdot3^{k-2}$ and a strict increase past $9W/8=3^k$ is mandatory. The case $k=1$ cannot even supply those two runs. Thus

$$
\boxed{m\le2k-2.}
$$

This is a necessary condition. It leaves cancellation cases with fewer nonzero digits. It does not settle the universal conjecture.

## Proof of the run law

Use integer lifts $X_i\in\{0,1,-1\}$ and coefficientwise lifts $U_i$ of $u_i$ preserving every zero coefficient, with $U_0=t$. Define

$$
F_r(b,z)=\frac{(b+z)^{3^r}-b^{3^r}}{3^r},\qquad
B_j=\frac{t^{3^j}}{3^j}-\sum_{i<j}F_{j-i}(X_i,U_i).
$$

The ghost identities give $B_j\equiv u_j\pmod 3$. Indeed the integral Witt addition polynomials as lifts give equality before reduction. A lift change by a multiple of 3 changes its $3^r$-th power by a multiple of $3^{r+1}$. Thus the sum is integral and its reduction is unchanged. In comparing terms of rational polynomials below, a coefficient of 3-adic valuation at least 1 can always be discarded. All other terms are kept until the relevant degree bound excludes them or they have integral coefficients.

### The coefficient estimate

Write $D_r=F_{r+1}-F_r$, $r\ge1$. For $b=\pm1$, through degree $9H(r+1)/8$ in $z$ the only term surviving modulo 3 is

$$
D_r(b,z)\equiv (-1)^r b\,z^{H(r+1)}.
$$

For the proof take $q=3^r$. The coefficient of $z^k$ in $F_r(b,z)$ is

$$
 b^{q-k}\frac{(-1)^{k-1}}k
 \prod_{j=1}^{k-1}(1-q/j).
$$

This formula also gives zero for $k>q$. The sign factor in $b$ is the same at both levels. In both products every nonconstant summand is divisible by $3^{r-\lfloor\log_3(k-1)\rfloor}$ for $2\le k$ in the range used, including the stronger even case below. Here the exponent is nonnegative. Therefore we can ignore $k$ when $\lfloor\log_3(k-1)\rfloor+v_3(k)\le r-1$. The linear term cancels directly.

* For $r=2s$, the estimate holds even through $5H(r+1)/4$. Indeed take $k\le(5/2)3^s$. Both summands in the test are at most $s$, and only $k=2\cdot3^s$ can make both equal $s$. In this case the sole denominator of valuation $s$ in the product is $j=3^s$. The product at the higher level minus that at the lower level equals $-2\cdot3^s$ modulo $3^{s+1}$. The sign and division by $k$ give $+b$.
* For $r=2s+1$, $k\le(9/2)3^s$. The test leaves $k=3^{s+1}$ and $4\cdot3^s$. At the former, the two denominators $3^s,2\cdot3^s$ contribute a sum proportional to $1+1/2$, divisible by 3. Both products are 1 modulo $3^{s+2}$, so this term vanishes after division. At the latter, the sole denominator of valuation $s+1$ is $3^{s+1}$. Again the difference is $-2\cdot3^s$ modulo $3^{s+1}$, giving $-b$ after the sign and division. This includes $s=0$.

For $b=0$, $D_r(0,z)$ has no terms below degree $3^r$.

### Induction over the interior word

The empty case has $u_1=-t-x_0t^2$. For a word ending at $x_n$ use

$$
 B_{n+1}-B_n=\frac{t^{3^{n+1}}}{3^{n+1}}-\frac{t^{3^n}}{3^n}
 -F_1(X_n,U_n)-\sum_{i=0}^{n-1}D_{n-i}(X_i,U_i).
$$

In $B_{n+1}$ the contribution $B_n-F_1(X_n,U_n)$ reduces at the relevant low degrees to $u_n$ for a zero digit, or $-x_nu_n^2$ for a nonzero digit. The omitted cubic has degree at least $3\operatorname{ord}u_n$, which exceeds $9W/8$ since appending a digit increases the weight by at most a factor of 2.

In this induction step $n$ names the final interior index. The following comparisons justify exactly which terms survive. They follow by substituting the two formulas for $H$.

* Splitting a run gives $H(a)H(b)\ge H(a+b)$ for $a,b>0$. Equality holds only for two odd lengths. Otherwise the ratio is $4/3$. Thus the weight of a word is at most $H$ of its length. To see the effect of a zero, merging across one zero costs $H(a+b+1)/(H(a)H(b))\ge9/8$ for positive $a,b$, with equality only for two even lengths. For an end zero the ratio is at least $3/2$. Extra zeros only increase this cost.
* The pure terms have degree at least $3^n>9H(n)/8$ for $n\ge1$. The term from $i=0$ starts at $H(n+1)\ge3H(n)/2$ modulo 3. For $i<n$ with $x_i=0$, the degree is at least $3^{n-i}$ times the prefix weight before $i$, while the suffix after the zero has weight at most $H(n-i)$. The ratio is at least $3/2$.
* For $1\le i\le n$ with $x_i\ne0$, the potential contribution starts at the prefix weight before $i$ times $H(n-i+1)$. For $i=n$ this is the displayed quadratic term. If this suffix crosses any gap, the ratio to $W$ is at least $9/8$. Equality requires two whole even runs separated by one zero. Cutting inside the first of those runs cannot give equality, since a split with an even suffix costs $4/3$.
* Consequently a trailing zero preserves the response through degree $W$, and strictly below $9W/8$. It also preserves it at that boundary if the word has no exceptional pair of even runs. For a final run of length $l$ only its full length and, when $l$ is even, splits into two odd pieces can contribute in the range strictly below $9W/8$. In the absence of the exceptional pair we may include the boundary.

We give the coefficient computation carefully because a nonzero leading term can have other terms very close behind it. Let the weight before the last run be $P$, the response there be $A$, and the final weight be $W=P H(l)$. Use $O_{>c}$ for terms of degree strictly above $c$.

**Odd final run.** For odd $l$ the sharper statement is
$$
 u_{n+1}=-b_1 A^{H(l)}+O_{>5W/4}.
$$
The term spanning the entire run uses the even-index coefficient estimate (or the direct quadratic for length 1). All proper internal splits have relative cost $4/3$. Any suffix crossing a zero into an odd final run costs at least $3/2$. All the other discarded terms also cost at least $3/2$. Thus only the stated term survives in this larger range.

**Even final run.** Through degrees strictly below $9W/8$ we have
$$
 u_{n+1}=\left(b_1-\sum_{j\text{ even}}b_j\right) A^{H(l)}
 +\text{terms beyond the specified range}.
$$
The boundary degree is included if there is no preceding even run separated from this one by exactly one zero. Indeed the direct contribution is $b_1A^{H(l)}$. At a split with odd initial length $h$ and odd remaining length $j=l-h$, the odd-run formula gives the response just before the suffix as $-b_1 A^{H(h)}+O_{>5P H(h)/4}$. Raise this to $H(j)=2\cdot3^{(j-1)/2}$. Squaring makes the error degree strictly larger than $(1+5/4)P H(h)$, and then Frobenius multiplies every exponent by $3^{(j-1)/2}$. The error therefore has degree above $9W/8$. The main term is $A^{H(l)}$, since $b_1^2=1$ and $H(h)H(j)=H(l)$. Its multiplier is $-b_{h+1}$. Adding the eligible terms proves the formula.

**Finishing the induction.** A trailing zero preserves the response through degree $W$ and up to the stated gap bound. If the prefix has already cancelled, raising its response to the indicated power preserves a relative lower bound on the order. Otherwise its leading coefficient is a unit and the even power gives 1. The displayed identities now give the exact test at $W$ and the gap whenever that test gives zero. In particular the gap assertion concerns a cancelled leading term. It does not assert that a response starting at $W$ has no higher coefficients nearby.
