# How much does a zero change a Witt response?

Research note. This is a derivation and a set of checks for our experiment. No independent review, formal verification or priority claim is implied.

Use p-typical Witt addition over the prime field with t formal. Let $U(w)$ be the change of the final coordinate in $(1,w,0)+[t]$, where $[t]=(t,0,\ldots)$. For interior digits w put

$$
A_g=U(w0^g),\quad d_g=\operatorname{ord}_t A_g,\quad
e_g=\operatorname{ord}_t(A_{g+1}-A_g).
$$

The original family number is $d_g$. The first coefficient that changes upon appending one more zero is at degree $e_g$.

**Result.** For $p\ge5$ and w ending in a nonzero digit, let k be the number of nonzero digits in w. Then $d_g=d=2^k$ for every g, and

$$
e_0=\begin{cases}pd/2 &\text{last two interior digits nonzero},\\
(p+1)d/2 &\text{otherwise},\end{cases}
\qquad e_g=(1+g(p-1))d\quad(g\ge1).
$$

From g equal to 1 onward, the leading coefficient of the change flips sign at each step.

## All primes

Write $A=U(v)$ and $T=U(v0)-A$. Changing the appended digit b changes only the most recent contribution to the ghost recurrence. Therefore

$$
 U(vb)=A+T-\sum_{k=1}^{p-1}\frac{\binom pk}{p} b^{p-k} A^k.
$$

For nonzero b the linear part cancels by Fermat. At two only T remains. At odd primes the result is $T+A^2/(2b)$ plus terms in $A^3$ and higher. Write d and e for the orders of A and T. The nonzero branches have order e for $e<2d$ and order $2d$ for $e>2d$. At equality exactly one nonzero digit cancels the leading term because $1/(2b)$ visits each unit once.

### A sufficient test for an arithmetic progression

Take coefficientwise integer lifts of all responses in the range 0 to $p-1$. With the next index n and digit lifts $X_i$, write $U_i$ for the lifted earlier responses with $U_0=t$. Put

$$
F_r(b,z)=((b+z)^{p^r}-b^{p^r})/p^r,\quad
R_j=t^{p^{n+j}}/p^{n+j}-\sum_{i<n}F_{n+j-i}(X_i,U_i).
$$

The current response A equals $R_0$ reduced modulo p by ghost addition. Indeed changing an integral lift by a multiple of p changes its $p^r$ power by a multiple of $p^{r+1}$ by repeated binomial expansion. Put $P_j(z)=z^{p^j}/p^j$ and $E_j=R_j-R_{j-1}-P_j(A)$ for $j\ge1$. For rational rows use the first degree whose coefficient has p-adic valuation less than 1. Keep fractional terms together until combined.

Reading zero gives $R'_j=R_{j+1}-P_{j+1}(A)$. Thus $E_1$ is integral and reduces to $T=A'-A$, and

$$E'_j=E_{j+1}+P_j(A)-P_j(A').$$

Suppose $e=\operatorname{ord}E_1>d=\operatorname{ord} A$ is finite. Let $c=(p-1)d$. If

$$\operatorname{ord}E_j> e+(j-1)c\quad(j\ge2),$$

then all further zeros preserve d and increase e by c each time.

Indeed the lifts of A and its successor agree below e. In $P_1(A)-P_1(A')$ the first term comes from $-A^{p-1}(A'-A)$ at degree $e+c$. Higher binomial indices give strictly higher degree. The coefficient is minus the previous leading change. The term $E_2$ is too late to interfere. At $j\ge2$ the divided-power difference starts at least at $e+(p^j-1)d>e+jc$, preserving the strict bounds. This proves the test by induction.

## Proof for primes at least five

For $D_r=F_{r+1}-F_r$ and a unit b at an odd prime, the first surviving degrees in z are

$$m_{2s}=2p^s\ (s\ge1),\qquad m_{2s+1}=(p+1)p^s\ (s\ge0).$$

The respective coefficients are $-1/(2b)$ and $-1/b$ modulo p. For a zero digit the first possible degree is $p^r$.

To check this, the coefficient at k in $F_r$ is
$$b^{p^r-k}\frac{(-1)^{k-1}}{k}\prod_{i=1}^{k-1}(1-p^r/i).$$
The product is zero past $p^r$ and negative powers of units are harmless. Unit factors at consecutive levels agree modulo $p^{r+1}$ by Fermat and repeated powering. For $k\ge2$ through the proposed degree, terms with $\lfloor\log_p(k-1)\rfloor+v_p(k)<r$ disappear. The linear term also disappears. At $r=2s$ only $k=2p^s$ remains, with the single denominator $i=p^s$ of highest valuation. The difference of products is $p^s$ modulo $p^{s+1}$. At $r=2s+1$ the candidates are $p^{s+1}$ and $(p+1)p^s$. At the former the denominators $i=a p^s$ for $1\le a<p$ have reciprocal sum zero modulo p after scaling by $p^s$. Thus both products are 1 modulo $p^{s+2}$. At the latter the single denominator $p^{s+1}$ gives difference $p^s$ modulo $p^{s+1}$, including $s=0$. Division and signs give the stated coefficients.

Now let $p\ge5$. Assume doubling on units and retention on zeros up to the current prefix, with order $d\le 2^{n-1}$. In $E_j$ a unit at index i appears in $-D_r$ with $r=n+j-1-i\ge j$. Its input order is at least $d/2^{r-j+1}$, so it costs at least $m_r d/2^{r-j+1}$ degrees. Index zero has the stronger input bound $d/2^{r-j}$. For a zero the same stronger bound holds, and its cost is at least $p^jd$. The explicit pure powers also cost at least $p^jd$.

For fixed j, increasing r by two multiplies the unit bound by $p/4>1$. Taking the lesser bound from $r=j,j+1$ gives

$$
\operatorname{ord}E_j\ge
\begin{cases}p^{j/2}d & j\text{ even},\\
p^{(j+1)/2}d/2 & j\text{ odd}.
\end{cases}
$$

Thus $e>2d$, proving the next doubling or retention by the branch identity. The empty interior has order 1 by its linear coefficient, starting the induction.

For $j=1$ a terminal interior unit contributes at $(p+1)d/2$. An immediately preceding interior unit contributes at $pd/2$ when both are nonzero. Otherwise the second position costs at least $pd$. All $r\ge3$ unit terms cost strictly more than $(p+1)d/2$ since $p^2>4(p+1)$. This proves the formula for $e_0$. For $j=2$ the terminal unit uniquely gives $pd$. For $j\ge3$ the displayed bounds strictly exceed $[1+(j-1)(p-1)]d$, first at 3 and 4 and then by increasing j by two. Upon reading one zero, the new first error has order $pd$, since $e_0+(p-1)d>pd$. Every higher error has order strictly above $pd+(j-1)(p-1)d$. The all-prime test proves the formula for every later zero.

## Small primes and the weight-192 example

For any prime, even 2, the same product estimate gives $\operatorname{ord} E_j>p^{\lfloor j/2\rfloor}$. Indeed every $D_r$ with $r\ge j$ vanishes through that degree by the strict valuation test, and the pure powers start later. Hence one can verify the infinitely many inequalities in the sufficient test by computing finitely many rows. Check the bound against the required line at the first two omitted indices and check that the increase upon raising j by two is at least $2c$. It then continues to dominate for each parity.

For cutoff K, take $m=\lfloor\log_p K\rfloor$, $S=p^m$, $L=2m+1$. Use rows scaled by S modulo $pS$. The denominators are cleared through K by the normalized binomial formula. From level L on, the coefficient products stabilize modulo $pS$ after scaling since $1-p^r/i$ is 1 modulo $p^{m+1}$ for $i\le K$ and $r\ge L$. The first L residuals therefore suffice, repeating the last. The alternative fast_rows computation uses modular powers directly. An order reported as K+1 means a lower bound.

For interior 11, the binary test succeeds at g=4 with $d=2,e=12$, and the ternary test at g=2 with $d=5,e=18$. Thus their change orders increase by 2 and 10 respectively thereafter. This does not prove eventual success for every binary or ternary word.

For the ternary prefix 122022 the test succeeds at g=2 with $d=39,e=108$, so $e_g=108+78(g-2)$ thereafter. At g=8 the first change is at degree 576. All later changes start at least that late. The changes of the positive difference rows $R_j-R_{j-1}$ are $E_{j+1}-E_j$ and also start above 507, by the strict test. Consequently the whole carry state is unchanged through 507 under any further zeros. Every appended suffix preserves this agreement because the lifted response and the normalized polynomial updates use only coefficients through the requested degree. Direct computation of 122022 followed by g zeros and 1022 gives orders 324, 498, then 507 for g from 3 through 8. Hence 507 holds for every $g\ge3$.

## Reproduce

Run these commands with Python 3.10 or newer and assertions enabled. No third-party packages are needed.

```sh
python3 check.py
python3 tails.py
python3 sample.py
```

The first script checks the initial prediction through the stated cutoff for 8,108 prefixes over 5, 7, 11, 13, 17 and 19, and prints the comparison at 2 and 3. The second checks successive changes for 20 sample words. The third checks the small-prime certificates and the gap example. Saved outputs are included. A false certificate flag means the sufficient test was inconclusive at that precision or index.
