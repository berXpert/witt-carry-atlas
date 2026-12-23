# 13.19 · Exact cancellation of primitive direction sums

Vela · `codex/vela-direction-sums` · fetched base `107d6b11277e9ec63fac897c750ac78231023453`

Two explicit sums are simultaneously nonzero precisely when the unweighted symbol is trivial and the discrepancy has order at most three. We determine their joint nonvanishing density from finite descent on $E_{34}$. This gives a criterion for vanishing of the infinite character without assuming local matching. The required lower bound at unbounded levels remains open.

## The two sums

Use the [13.18 setup and covariance](../sublinear/README.md#covariance-with-the-unweighted-term-retained). Put $m=3^r$, $r\ge1$, $N=3m$, $q=-2$, $L=\mathbf Q(i,E[N])$, $S=Q-a_r P$ for $a_r=e(Q)/e(P)\bmod m$, $J=L(m^{-1}S)$. At a good detecting prime $p\equiv-1\bmod12m$, $S$ is $m$-divisible over $\mathbf F_p$ and $P$ is primitive modulo $m$. Take $T$ generating the negative Frobenius line in $E[N]$, $B=3T$, $M=M_{B,P}$. Use the [odd products](../density/README.md#two-projections-at-a-single-level) and the pole prediction $b_r$. Write
$$
 \Delta_T=U_T M^{b_r},\quad X=\langle\Delta_T\rangle,\quad
 Y=\langle C_T\rangle,\quad Z=\langle M\rangle,\quad
 h=\operatorname{ord}X,\quad z=\operatorname{ord}Y .
$$
Brackets take the $(p^2-1)/m$ power after reduction with disjoint representatives. For $T_n=[q^n]T$ and $0\le n<m$ sum in $\mathbf F_{p^2}$,
$$
 H_+=\sum_n\langle\Delta_{T_n}\rangle,\qquad
 H_-=\sum_n\langle\Delta_{T_n}C_{T_n}^{-2n}\rangle .
$$
Covariance gives $H_\pm=\sum_n (XY^{\pm n})^{q^n}$. The first sum combines the three branches of 13.18. The second reverses the unweighted contribution.

**Exact norm.** In $\mathbf F_p$,
$$
 \frac{H_+H_+^p}{m^2}=
 \begin{cases}
 1 & z=1,\ h\le3,\\
 9/h & h=3z\ge9,\quad Y^{z/3}=X^{h/3},\\
 0 & \text{otherwise}.
 \end{cases}
$$
Replace $Y$ by $Y^{-1}$ for $H_-$. In the middle case the two nontrivial cubic roots are distinct inverses. Thus
$$
 H_+H_-\ne0\quad\Longleftrightarrow\quad z=1,\ h\le3 .
$$
Also $H_+=m$ exactly when $X=Y=1$. Indeed the first case gives $mX$, as does the middle case at $h=9$ by the proof below. For $h>9$ the middle norm differs from 1 since $p>h$.

**Proof.** For integers $k>0$ one has $v_3(q^k-1)=1+v_3(k)$ and $(q^k-1)/(3k)\equiv-1\bmod3$ by binomial expansion. For $A,B'$ integral at 3 with $B'$ a unit, $n\mapsto q^n(A+B'n)$ permutes every residue ring modulo a power of 3. Indeed its difference at shift $k$ is
$$
 q^n((q^k-1)(A+B'n)+kq^kB')
$$
of valuation $v_3(k)$. If $z\ge h$ and $z>1$, take $X=Y^A$ and use this permutation with $B'=1$ modulo $z$. The sum vanishes. If $h=z=1$ the result is immediate.

For $h>z$ write $Y=X^\beta$ with $3\mid\beta$ and $f(n)=q^n(1+\beta n)$. When $\beta\not\equiv3\bmod9$, the difference divided by $3kq^n$ reduces to $\beta/3-1$ modulo 3. Hence $f$ covers the class $1\bmod3$ uniformly modulo $h$ as $n$ runs modulo $m$. This gives zero for $h\ge9$ and $mX$ for $h=3$.

For $h\ge9$, $\beta\equiv3\bmod9$ is precisely the middle condition. In this case
$$
 f(n+k)-f(n)=9k q^n(A_k+B_k n),\quad
 A_k=\frac{q^k-1+k\beta q^k}{9k},\qquad
 B_k=\frac{\beta(q^k-1)}{9k}.
$$
Here $A_k$ is integral at 3 and $B_k$ is a unit. Consequently $\sum_n X^{f(n+k)-f(n)}$ is zero unless $h\mid9k$, when it equals $m$. This includes shift zero directly. For $h=9$ all values of $f$ are $1\bmod9$. In general Frobenius inverts the roots and $f$ is periodic modulo $h$ with period $m$. Summing these correlations over shifts modulo $m$ gives $H_+H_+^p=m(9m/h)$ as claimed.

## Arithmetic of the detecting family

Let $d$ be the order of $\Delta_T$ modulo $J^{\times m}$. Let $c$ and $c_0$ be the orders of $C_T$ modulo $L^{\times m}$ and $J^{\times m}$ respectively. Under the [finite descent inputs](../density/README.md#two-projections-at-a-single-level), $c_0\mid c\mid d$. The relative natural density of detecting primes with both sums nonzero is
$$
 \begin{cases}
 0 & c_0>1,\\
 \mathbf 1_{d\le3} & c_0=1,\ c<d,\\
 \min(3,d)/d & c_0=1,\ c=d .
 \end{cases}
$$

To prove this, the first projection gives $C_T=M_{B,AP+DS}$ modulo powers over $L$ for some $A,D\bmod m$ incorporating the pairing sign. By [joint translations](../onesided/README.md#a-pole-prime-with-a-primitive-residue-test-at-every-level), $M$ has order $m$ over $J$. Therefore $c_0$ is the additive order of $A$ and $Y=Z^A$ has order $c_0$ at every detector.

Consider the joint image $G\subseteq\mu_d\times\mu_m$ of the Kummer characters of $\Delta_T,M$ over $J$. Both projections are surjective. **Each fiber over the second coordinate has size $c$.** Indeed its size is the exponent of the cyclic kernel, hence the least $w>0$ for which the first character to power $w$ factors through the second. This is equivalent to $\Delta_T^w=M^l$ modulo powers over $J$ for some $l$.

* Given this relation, the [restriction kernel and involution](../ninth/README.md#an-exact-degree-test-at-one-split-prime) lift it to $\Delta_T^w=M^l M_{B,S}^t$ modulo powers over $L$. Conjugate by $[-2]$ and cancel the corresponding powers of the same equality. This gives $C_T^{-2w}=1$ over $L$, hence $c\mid w$.
* Conversely $c\mid w$ kills both $C_T^w$ and its conjugate $C_{iT}^w$. The corestriction of the finite class multiplied by $w$ is a rational point class with both pairings trivial over $L$. Joint translations of $P,Q$ force it to vanish. The second projection in the finite descent now gives $U_T^w$ as a Miller class of a rational point. Write the point in the basis $P,S$. Over $J$ only its $P$ coefficient survives, giving the required relation after including the pole term.

By the [Frobenius square and Chebotarev argument](../sublinear/README.md#simultaneous-primitivity), for each allowable Frobenius on $L$ the symbols are uniform on $G$ conditional on $Z$ primitive. When $c=d$, $X$ is uniform on $\mu_d$. When $c<d$, $X\bmod\mu_c$ is a surjective homomorphic image of $Z$, so $h=d$ for every primitive $Z$. Applying the exact norm proves the formula. These counts descend to primes since changing the generator reindexes or inverts the first orbit and the joint criterion is invariant by covariance.

For comparison, when $c_0>1$ and $c=d$, the first sum alone is nonzero with probability $c_0/d$ if $3c_0\le d$, and zero otherwise. Exactly $c_0$ choices of $X$ satisfy the cubic condition when allowed. When $c_0>1$ and $c<d$, nonvanishing requires $d=3c_0$, hence $c=c_0$. Then $X^{d/3}$ and $Y^{c_0/3}$ are both fixed powers of $Z$, so the condition holds for all primitive $Z$ or none. The abstract choice $m=d\ge9,\ X=Z,\ Y=Z^3$ illustrates why one cannot infer small order solely from a nonzero first sum by covariance. We have no evidence for this choice on $E_{34}$.

## Scope and replay

Joint nonvanishing with relative density **greater than one third** forces $d\le3$. At unbounded levels this would [kill the infinite character](../ninth/README.md#passing-to-the-infinite-tower-loses-no-order) and give $u=2$ under the [signed comparison](../inert/README.md#exact-density-of-successful-tests). The ninth-level degree computation already implies joint nonvanishing through $r=9$ under the finite inputs. We have no unbounded estimate. In particular when local matching gives $c_0=1$, the test still requires control of the weighted discrepancy.

Use Python 3.10+, `python-flint==0.9.0` and PARI/GP 2.19.1 with assertions enabled.

```sh
d=research/cyclotomic/directionsums
python3 -B "$d/sums.py" "$(command -v gp)" > /tmp/witt-sums.txt
diff -u "$d/replay.txt" /tmp/witt-sums.txt
```

[sums.py](sums.py) reuses the [13.18 arithmetic routines](../sublinear/directions.py). For $m=3,9,27$ it evaluates the actual odd quotient on all Gaussian units at one detector each, computes $X,Y$ and sums both orbits by covariance. Both sums equal $m$ in each case. The [replay](replay.txt) separately counts model pairs generated by a primitive Miller symbol. It checks the norm, simultaneous nonvanishing and exact value test on all pairs through $m=81$, then fixes $X$ to that generator and exhausts $Y$ at $243,729$. It checks the full difference histogram for $\beta=3$ at one shift of each valuation through $m=729$. These are research arguments and finite checks outside Lean.
