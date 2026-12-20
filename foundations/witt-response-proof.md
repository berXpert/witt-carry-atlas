# Why the first response doubles for primes at least five

## Result

Take a prime $p\ge5$, a vector $x=(x_0,\ldots,x_{m-1})$ over $\mathbb F_p$, and $m\ge2$. Use $p$-typical Witt addition in $W_m(\mathbb F_p[t])$ and define

$$
u_j(t)=(x+(t,0,\ldots,0))_j-x_j.
$$

The order of a nonzero polynomial here means the least exponent with nonzero coefficient. We keep $t$ formal throughout.

* If $x_0=0$, all $u_j$ with $j\ge1$ vanish.
* If $x_0\ne0$, then
$$
\operatorname{ord}_t u_{m-1}=2^{\#\{i:1\le i\le m-2,\ x_i\ne0\}}.
$$

This result is specific to the indicated perturbation over the prime field. The proof below is a direct derivation. The numerical checks are separate and the proof has not been formalized in Lean.

## The numerical check at p = 5

At ten coordinates there are eight intermediate positions. For exactly $k$ nonzero intermediate coordinates, the count of vectors is $20\binom8k 4^k$. The factor 20 consists of four nonzero choices for the first coordinate and five unrestricted choices for the last. There are also $5^9$ silent vectors.

| Leading order | Count |
|---:|---:|
| Silent | 1,953,125 |
| 1 | 20 |
| 2 | 640 |
| 4 | 8,960 |
| 8 | 71,680 |
| 16 | 358,400 |
| 32 | 1,146,880 |
| 64 | 2,293,760 |
| 128 | 2,621,440 |
| 256 | 1,310,720 |
| **Total** | **9,765,625** |

For each length from two to ten, I evaluated the Witt equations through degree 270. I fixed the first coordinate to 1 and enumerated every possible interior. Multiplication by the Teichmüller vector of a nonzero scalar $a$ multiplies every coordinate by $a^{p^i}=a$ over the prime field and rescales the perturbation variable. Neither the order nor coefficient vanishing changes. The final input coordinate cancels from its own response. These two facts justify the count from normalized cases. At ten coordinates all 390,625 normalized cases matched the formula.

### Leading orders and later terms

The requested orders are absent as first responses at five. Their coefficients can still appear later. For comparison, the twelve-coordinate calculation at three has examples of all three leading orders.

| Exponent | First response at 3, length 12 | First response at 5, length 10 | Nonzero coefficient at 5, length 10 |
|---:|---:|---:|---:|
| 5 | 108 | 0 | 7,200 |
| 25 | 360 | 0 | 349,280 |
| 125 | 60 | 0 | 3,100,700 |

Each row counts vectors. A vector can have several nonzero coefficients. In the five-adic experiment, exactly one of five choices for the next intermediate coordinate keeps the previous order. The other four double it. Thus the fraction retaining the previous order among active vectors is exactly one fifth at every extension.

## Proof

### 1. Make the carry polynomial precise

The standard Witt polynomials are $w_n(X)=\sum_{i=0}^n p^i X_i^{p^{n-i}}$. The integral Witt addition polynomials add the values of these polynomials before reduction modulo $p$. Choose integer lifts $X_i$ of $x_i$, with lift 0 for 0, and lifts $U_i$ of $u_i$ that preserve all zero coefficients. In particular $U_0=t$. Put

$$
F_r(X,U)=\frac{(X+U)^{p^r}-X^{p^r}}{p^r},\qquad
B_n=\frac{t^{p^n}}{p^n}-\sum_{i<n}F_{n-i}(X_i,U_i).
$$

Then $B_n$ is integral and reduces to $u_n$ modulo $p$. Indeed, using the actual integral addition polynomials for the lifts gives the exact identity by ghost addition. Replacing an output lift by another lift differing by a multiple of $p$ changes its $p^r$-th power by a multiple of $p^{r+1}$, by iterating the binomial theorem. Each replacement therefore changes $B_n$ by a multiple of $p$.

If $x_0=0$, substitution into the ghost identities shows that the sum has first coordinate $t$ and every other coordinate unchanged. Otherwise $u_1$ has linear coefficient $-x_0^{p-1}=-1$, so its order is one.

### 2. Bound how early the older coordinates can intervene

For $r\ge1$, the coefficients of $U^k$ in $F_{r+1}(X,U)-F_r(X,U)$ are divisible by $p$ for

$$
1\le k\le 2^{r+1}.
$$

Here divisibility is interpreted for rational coefficients using the usual $p$-adic valuation. To check it, note $2^{r+1}<p^r$. The coefficient in $F_r$ is

$$
X^{p^r-k}\frac{(-1)^{k-1}}{k}
\prod_{j=1}^{k-1}\left(1-\frac{p^r}{j}\right).
$$

If $X=0$ both coefficients vanish. For a unit $X$, the powers of $X$ at levels $r+1$ and $r$ agree modulo $p^{r+1}$ by Fermat's theorem and repeated raising to the $p$-th power. For $k=1$ this suffices. For $k\ge2$, each product differs from 1 by a multiple of $p^{r-L}$, where $L=\lfloor\log_p(k-1)\rfloor$. After division by $k$ it is enough to show

$$
L+v_p(k)\le r-1.
$$

* If $r=2s+1$, then $k\le4^{s+1}<p^{s+1}$, so both terms are at most $s$.
* If $r=2s$, then $k\le2\cdot4^s<2p^s$. Both terms are at most $s$, and they cannot both equal $s$. That would require $k>p^s$ and $p^s\mid k$, forcing $k\ge2p^s$.

This proves the coefficient bound.

### 3. Each intermediate digit either preserves or doubles the order

Suppose $u_n$ has order $d$ with $n\ge1$ and the claim holds up to that point. Then $d\le2^{n-1}$ and for $i<n$ we have $2d\le2^{n-i+1}\operatorname{ord}_t U_i$, including $i=0$.

Compare $B_{n+1}$ and $B_n$ through degree $2d$. Their pure powers of $t$ have degree at least $p^n>2d$. Every older term cancels modulo $p$ through this degree by step 2 with $r=n-i$. Only the new term $-F_1(X_n,U_n)$ remains in the difference. Its first two powers give

$$
u_{n+1}\equiv (1-x_n^{p-1})u_n
+\frac12 x_n^{p-2}u_n^2
\pmod {t^{2d+1}}
\quad\text{in }\mathbb F_p[t].
$$

If $x_n=0$, the linear term survives. If $x_n\ne0$, Fermat's theorem kills the linear term and the quadratic coefficient is nonzero. The respective orders are $d$ and $2d$. Induction proves the result.

### Why three is different

At $p=3$ the estimate $2^{r+1}<p^r$ already fails for $r=1$. The older carry terms can intervene early enough to cancel the predicted leading term. For example, with $x=(1,1,1,0)$ in characteristic three, the last response begins at degree 5, whereas the doubling rule would give degree 4. The proof above does not settle the missing powers of three at arbitrary depth.

## Background definitions

* [Mathlib on Witt polynomials](https://leanprover-community.github.io/mathlib4_docs/Mathlib/RingTheory/WittVector/WittPolynomial.html)
* [Mathlib on the integral structure polynomials](https://leanprover-community.github.io/mathlib4_docs/Mathlib/RingTheory/WittVector/StructurePolynomial.html)
