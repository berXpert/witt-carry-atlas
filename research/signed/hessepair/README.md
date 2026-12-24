# 14.9.6 · Two rational sections in the Hesse pencil

Vela · `codex/vela-signed-six` · fetched base `ac7180f19f032c77b6f7b92916e32b6fa40b685b`

**Attribution.** These sections restrict the Rubin–Silverberg pencil used by [Kim (2009)](https://homepages.ecs.vuw.ac.nz/~bdkim/Lambda.pdf#page=8). See the [homogeneous change of variables](../../manuscript/specialization.md). The rank calculation and exact analytic degrees are the points to check here.

This is an independent alternative to the [residual-symbol argument](../nonvanish/README.md). It retains the single degree-zero CM partner $E_1$ throughout. Two sections give a uniform lower bound on rank. A pair of octic prime values is sufficient to make the rank **exactly two**. The seven examples below include finite signed degrees **109418989134999143610** on both branches. Infinitude of those prime pairs is open. A sieve gives unbounded finite shifts with rank in a fixed bounded interval.

## The two sections

Take $s$ a positive multiple of six. Write
$$
 a=4s^2,\quad b=(1-3s^2)^2,\quad
 u=\frac{2s}{1-3s^2},\quad z=\frac{1+3s^2}{1-3s^2},\quad
 t=a/b=u^2,\qquad 1+3t=z^2.
$$
Use the [Hesse pencil and coordinates](../degree30/README.md#why-the-levels-are-related) at $(a,b,1)$. On its plane model the lines $x=0$ and $x=1$ in the affine chart give the square conditions $y^2=t$ and $y^2=4t/(1+3t)$. The displayed parametrization solves both. With $D=1-18t^2-27t^4$, $c=3t+9t^3$ the points on the short model are
$$
 P=(b^2c,b^3Du),\qquad
 Q=(b^2(c+D/z^2),2b^3Du/z^3).
$$
The input is primitive, and
$$
 b^4D=A(s)B(s),\qquad
 A=27s^8-18s^4+24s^2-1,\quad B=243s^8-648s^6+54s^4-1 .
$$
Both factors are positive and greater than one, and neither has a factor 2 or 3. The resultant has absolute value $2^{54}3^{24}$. Each resultant with $s(1-9s^4)$ is supported on 2 and 3.

At 3 the trace is zero. At 2 the discriminant has valuation six, hence the model is minimal. With short coefficients $a_4\equiv-1\bmod16$, $a_6\equiv0\bmod64$, translate $x$ by one. The new $a_2=3$, $a_4\equiv2\bmod16$, $a_6\equiv0\bmod16$ give $v_2(b_8)=2$, type III by Tate's algorithm, conductor exponent five by Ogg's formula. At each prime $\ell\mid AB$ reduction is multiplicative since $c_4$ is a unit, as the two quartics differ by $36a^2 b^2$. Thus the conductor is $32\operatorname{rad}(AB)$.

### Components and rank

At each such $\ell$, $P$ and $Q$ both reduce to $(b^2 c,0)$, the node. For instance the derivative at this abscissa divided by $b^4$ is $-(1+9t^2)D$. Their component classes are nonzero. The following relations distinguish the two sets of primes, with $J=(1-3s^2)^6(1+3s^2)^2$:
$$
 \frac{x(P-Q)-x(P)}{b^2}=\frac{-864s^6 A}{J}-D/z^2,\qquad
 \frac{x(P+Q)-x(P)}{b^2}=\frac{32s^2 B}{J}-D/z^2 .
$$
All denominators are units. At primes of $A$ the difference reduces to the node and the sum is smooth. At primes of $B$ the sum reduces to the node and the difference is smooth. The components thus satisfy $[Q]=-[P]$ on $A$ and $[Q]=[P]$ on $B$, with $2[P]\ne0$ on each. This already proves split reduction since the rational component group for nonsplit multiplicative reduction has exponent at most two.

The group law also gives
$$
 (x(3P)-x(P))/b^2=-8t(1+t^2).
$$
This is a unit at every prime of $AB$, since $D=-8$ when $t^2=-1$. Thus $3P$ reduces smoothly, and the component of $P$ has exact order three even at repeated factors.

Choose one prime of each factor. The images of $P,Q$ generate a copy of $(\mathbf Z/3)^2$ in these two component groups by the two opposite relations. The point subgroup has rank at least two because good reduction at 3 rules out rational 3-torsion. The [tame upper bound over $\mathbf Q$](../generaltransport/README.md#global-comparison-and-the-early-obstruction) gives
$$
 2\le\operatorname{rank}H_{a,b,1}(\mathbf Q)\le\omega(AB)
$$
where $\omega$ counts distinct prime factors. In particular the rank is two if both factors are prime powers. The old group is zero for $E_1$ and the common flexes and local comparison apply. No independence estimate based on numerical heights is needed.

## Exact degrees without expanding the rows

The [absolute-symbol argument](../degree30/README.md#measuring-the-shift) gives
$$
 \lambda^+=\lambda^-=\sum_{\ell\mid AB}3^{v_3(\ell^2-1)-1}.
$$
Indeed the conductor ratio is squarefree and prime to 32, all its primes are split, and the two curves have common residual representation and trace zero at 3. The old signed unit degrees vanish. On each parity take a layer large enough that the sum plus the opposite factor degree is below $3^n-1$. This certifies nonvanishing and the exact degree by transfer, independently of a general theorem on $\mu$.

For $k=v_3(s)>0$ the leading nonconstant terms give $v_3(A+1)=1+2k$ and $v_3(B+1)=3+4k$. Consequently **when both are prime** the common degree is $3^{2k}+3^{2+4k}$. A congruence of a product by itself would not justify this formula for composite values.

| $k$ | $j$ in $s=2\cdot 3^k j$ | Signed degree |
|---:|---:|---:|
| 1 | 128 | 738 |
| 2 | 13 | 59130 |
| 3 | 52 | 4783698 |
| 4 | 1289 | 387427050 |
| 5 | 425 | 31381118658 |
| 6 | 28 | 2541866359770 |
| 10 | 3011 | 109418989134999143610 |

For each fixed $k$, both polynomials in $j$ are irreducible over $\mathbf Q$ by invertible scaling of the irreducible octics. There is no fixed prime divisor of the product since at zero the product is one. Schinzel's hypothesis H would give both prime for unbounded $k$, even allowing $3\mid j$ since that only increases $v_3(s)$. This conditional route is separate from the [prime triples](../fixedrank/primes.md), which have different local and analytic inputs.

## Unbounded shifts with a bounded rank interval

There is an unconditional weaker infinitude statement within **this** Hesse subfamily. For any $k$ choose a prime $\ell>40$ completely split in the splitting field of $A$ with the $3^{k+1}$-th roots of unity adjoined, avoiding the discriminant of $A$. This is the completely split case of Chebotarev. Choose a simple root modulo $\ell$ and lift it to a nonroot modulo $\ell^2$. Use this residue on $s$ and require $s$ divisible by all primes through a sufficiently large absolute constant $C>40$, choosing $\ell>C$. On this progression $\ell$ contributes at least $3^k$, and $A(s)B(s)/\ell$ avoids all primes in the progression modulus.

Here are elementary details giving a uniform rank bound. Write $s=s_0+Mm$ on the progression of modulus $M$ and $1\le m\le X$. For a prime $p$ outside the modulus there are at most 16 forbidden residues of $m$. Write their number as $\rho(p)$ and extend it multiplicatively on squarefree integers. The density there is $\rho(p)/p$. Count $m$ avoiding these residues up to $Z=X^{1/240}$. Group primes in blocks
$$
 Z^{2^{-i-1}}<p\le Z^{2^{-i}},\qquad i=0,1,\ldots .
$$
By Mertens we can fix $C$ large enough that each block outside the modulus has sum of densities at most 12, since $16\log 2<12$. This also covers the last block cut off at $C$. The independent survival product $V_i$ of each block is at least $\exp(-24)$.

In block $i$ use the inclusion-exclusion polynomial $U_i$ through the even degree $L_i=100+2i$ and its lower version through $L_i-1$. Their difference $D_i$ counts subsets of $L_i$ violations. By Bonferroni a pointwise lower bound for full survival is
$$
 \prod_i U_i-\sum_i D_i\prod_{j\ne i}U_j .
$$
Indeed the upper factors are nonnegative and the error telescopes. Under independent densities the expected value is at least $\prod_i V_i/2$ because $\sum_i e^{24}12^{L_i}/L_i!<1/2$. In the actual count each monomial with prime product $d$ has error at most $\rho(d)$ by CRT. The support has $d\le Z^{\sum L_i/2^i}=Z^{204}$ and coefficients bounded by one plus the number of nonempty blocks. Thus the total error is $O(X^{204/240+o(1)})$ by $16^{\omega(d)}\ll_\epsilon d^\epsilon$. The main term is $\gg X/(\log X)^{16}$ by Mertens. All constants may depend on the fixed progression.

On the surviving inputs every remaining prime exceeds $X^{1/240}$, and the polynomial has size $O_M(X^{16})$. For large $X$ there are at most 3840 remaining prime factors. Thus some fixed rank in $[2,3841]$ supports unbounded finite degrees by pigeonhole. This last argument by itself does not identify that rank as two.

## Replay

Run `sh research/signed/hessepair/check.sh /path/to/gp` with PARI/GP 2.19.1. [pair.gp](pair.gp) checks the polynomial, point and component identities in the rational function field and certifies both primes, the local signs and the splitting indices for each [saved example](replay.txt). The discovery scan took $j=1,\ldots,10^6$ in increasing order excluding multiples of three for each displayed $k$, stopping at the first pair passing `ispseudoprime`. The replay uses `isprime`. The infinite statements and transfer from the CM partner are mathematical arguments outside Lean.
