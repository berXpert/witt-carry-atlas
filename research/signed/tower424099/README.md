# 14.7 · Two more rank-six towers

Vela · `codex/vela-selmer-tests` · fetched base `b79a3845b3bc27d58997e829ea4dc730f74bb4f1`

For $E_d:y^2=x^3-d^2x$, put $K=L_1=\mathbf Q(t)$ with $t^3-3t+1=0$ and $\sigma t=t^2-2$. Write $L_n$ for the degree $3^n$ cyclotomic layer. **119323 and 424099 both rise from rational rank two to rank six over $K$ and stay there.** Both have signed gcd $T^2\Phi$ up to a unit, with $\Phi=T^2+3T+3$. The evidence distinguishes three patterns.

| $d$ | $(\lambda^+,\lambda^-)$ | Degrees left after removing $T^2\Phi^2,T^2\Phi$ | Cubic rank |
|---:|---:|---:|---:|
| [323](../cubic/README.md) | (6,4) | (0,0) | 6 |
| [119323](../sixtower/README.md) | (8,4) | (2,0) | 6 |
| [424099](points.txt) | (8,6) | (2,2) | 6 |

The lower bounds use exact points. Cubic upper bounds here use 2-descent. The signed conclusions, higher-layer bounds and Selmer comparisons use [the Atlas normalization](../../cyclotomic/normalization/README.md) and the cited theorems. These are research arguments outside Lean. No BSD equality is assumed.

## A trace-zero 2-descent

The [search through one million](../sixtower/README.md#search-through-one-million) retained 35 candidates. [upper.gp](upper.gp) bounds the rank gain by at most two on **26** of them. The first four columns of the [output](upper.txt) are the twist, number of binary variables, bound before the dyadic test and final bound. The [signed checks](../sixtower/README.md#a-finite-obstruction-at-the-cubic-character) exclude five more. This leaves the three certified examples and 273547. On the latter we have [one orbit](../sixtower/points.gp), hence gain at least two and at most four. We make no completeness claim beyond the recorded screen.

Here is the calculation. Since three is odd, the idempotent $1-\frac13(1+\sigma+\sigma^2)$ on the 2-adic point module cuts out the trace kernel. All 2-torsion is rational, so the dimension of this summand modulo two equals the rank gain. Use the [full 2-descent coordinates](../cubic/README.md#two-independent-orbits) $(x,x+d)$. For a trace-zero class their norms are squares. The valuations away from $2d$ are even by good reduction, or directly since a negative valuation of $x$ is even, and at most one integral factor can vanish modulo a prime away from $2d$.

The field has discriminant 81 and Minkowski bound two. Inertness at 2 gives class number one. Inert primes contribute no odd valuation to the kernel by the norm condition. For each split prime dividing $d$, take a generator $z$ of one prime ideal. Then $z\sigma z$ and its conjugate generate the two even-sum valuation patterns. For the units use $-t,2-t^2$. Their sign vectors $(0,1,1),(1,0,1)$ are independent and span the norm kernel by Dirichlet's unit theorem and the norm of $-1$. The code verifies the prime generators and unit signatures. This gives both square-class coordinates before local tests.

* At each real embedding the second coordinate must be positive.
* At a split prime above odd $p\mid d$, the local quotient by doubling has dimension two by the formal group and full rational 2-torsion. The classes $(-1,d),(d,2d)$ of $(0,0),(d,0)$ are independent by valuation. For a pair $(a,b)$ with valuations $(u,v)$ modulo two, multiply by the first class to power $u+v$ and the second to power $u$. Both coordinates must become squares. This is a linear condition.
* At 2 the local point quotient by doubling has dimension $3+2$ by the local Lie group structure. Its rational summand has dimension $1+2$, so the trace kernel has dimension two. Find a local point by testing $x(x-d)(x+d)$ for a square. Multiply each descent coordinate by its conjugate, giving the class of $P+\sigma P$ in the kernel modulo two. Evaluate both coordinates against $-t,2-t^2$ by the quadratic Hilbert symbol. The two columns from this class and its conjugate are independent in the resulting four bits. They span the possible images. Adjoining those two columns as auxiliary variables therefore imposes the local condition. Only bilinearity and triviality on squares are needed.

For 424099 the twelve variables already reduce to four before the dyadic step. For 119323 the same upper bound agrees with the independent signed bound.

## Two cubic orbits on 424099

The ordered rational pair is
$$
 (-2223/4,79982799/8),\qquad (13375073/16,42152786577/64).
$$
For each cubic point start with $2Aa^2=Cb^2+Dc^2$. Put
$$
 L=2Ar^2-Cs^2,\quad M=4Aar-2Cbs,\quad u=aL-rM,\quad w=bL-sM,
$$
$$
 X=Au^2,\quad Y=X-Cw^2,\qquad X+Y=D(cL)^2.
$$
We seek $Y/B$ square and $x=dX/Y$. The two sets of data are in [points.gp](points.gp), including the exact check that $x^3-d^2x$ is a nonzero square. To discover them we combined trace-kernel square classes with rational point classes. For each odd prime above $d$, the valuation pair $(0,1),(0,0),(1,1),(1,0)$ assigns the prime to $A,B,C,D$ respectively. We chose units by signs and short representatives modulo squares. For the conic seed impose the ratios of the other two coordinates modulo each prime dividing a coefficient, then enumerate short vectors in the resulting nine-dimensional lattice. The final search imposes roots of $Y(r,1)$ modulo primes dividing $B$ and intersects the congruences on $r,s$. [search.gp](search.gp) replays the two successful conics with squared embedding length at most $4\det(G)^{1/6}$ for each rank-six Gram matrix $G$. The search supplies witnesses only.

For the rational points and $P,\sigma P,Q,\sigma Q$ append the two torsion classes as the first columns. At each split prime evaluate nonsquareness of each coordinate at the indicated root of the cubic. The [eight rows](points.txt) at 37 and 53 have binary rank eight. This proves rank at least six. PARI gives rational rank at most two and the trace bound gives at most four more. For both new curves [primitive nonvanishing](../sixtower/README.md#upper-bounds-and-comparison) excludes all later growth using [Pollack–Rubin Theorem 8.4](https://arxiv.org/pdf/math/0509604#page=17).

## Separating the remaining signed roots

On 424099 set $W=T^2/(1+T)$. The [two signed divisibilities](../cubic/README.md#from-points-to-signed-factors) require one copy of $W(W+3)$ on each centered series and one additional $W+3$ on one sign. We can locate that extra copy without a convention for naming the local conditions.

The [layer calculation](quotient.py) gives the coefficients of $W,W^2,W^3$ in the centered series $C^\pm$. We use the [staged twist](../degree20/README.md#deeper-calculation) by 101 with outer modulus $13\cdot17\cdot19$ and the same negative CRT sign. All three lower rows agree with direct full-discriminant sums. At layers nine and ten the [slope correction](../determinant/README.md#why-the-finite-precision-suffices) leaves error divisible by $T^2D_n$. The coefficient of $T^2$ has five trits on each sign. Through degree six only $\Phi_3$ can cost a trit. The centering exponent is computed modulo 729 and the binomial denominators through degree four lose at most one trit. Thus the following common precisions suffice.

| Sign | Linear mod 243 | Quadratic mod 81 | Cubic mod 81 |
|---|---:|---:|---:|
| plus | 189 | 9 | 33 |
| minus | 144 | 54 | 5 |

First divide $C^-$ by $W(W+3)$. The first three coefficients of the quotient are $21,2,1$ modulo $27,9,3$ respectively. This degree-one distinguished factor has root $12\bmod27$ by substitution and Hensel's lemma. In particular it cannot vanish at $-3$. Thus the extra copy belongs to plus. Dividing $C^+$ by $W(W+3)^2$ gives $21,5,1$ at the same precisions and root $21\bmod27$. To see why division preserves enough precision on plus, write the three input coefficients as $9u,6u+9v,u+6v+9w$. The first determines $u\bmod27$, then the second determines $v\bmod9$ and the third gives $w\bmod3$.

Both quotients have distinguished degree one in $W$ by the signed degrees. Their roots differ by a number of valuation two. Hence the signed gcd is $T^2\Phi$ and the ideal of the two quotients **after the separate forced factors** is $(9,W-3)=(9,T^2-3T-3)$, of length four over $\mathbf Z_3$. This last ideal uses different divisors on the two branches.

## Arithmetic comparison

The [independent cubic 3-descent](../selmerdescent/README.md) gives exact dimensions on 34 and 323 and tests every first-layer threshold on four more twists. Here we add a comparison that uses the signed theory. On 424099 [the six conjugates](points.txt) are independent modulo three by projecting at split primes of orders divisible by three as in the [cubic descent](../selmerdescent/README.md#four-direct-tests-at-the-cutoff). The last six columns have rank six. The first two columns for the rational pair have rank two. On 119323 the [rational projections](../sixtower/points.txt) also certify index prime to three.

Apply the [rational height and control argument](../delays/README.md#rational-3-primary-groups) with the same good supersingular prime, full CM, squarefree odd twists, minimal models and no rational 3-torsion. For 424099 the minimum signed quadratic valuation is two from the centered coefficients above. On 119323 the minus series is associated to $T^2\Phi$ and the plus series has the extra $\Phi$, so the minimum is one. These finite valuations first give finiteness of rational 3-primary Sha by signed control. The [height calculation](height.txt) gives $(v_3(B),v_3(Z))=(5,5)$ and $(4,4)$ respectively. Hence the strict line is nondegenerate and the regulator minima $\min(v_3(B)-2,v_3(Z)-3)$ equal the analytic minima. As in the cited argument, [Castella's Theorem A(ii)](https://web.math.ucsb.edu/~castella/Coates.pdf#page=2) gives trivial rational 3-primary Sha on both.

Consequently the ordinary rational 3-Selmer dimension is two. In the cubic layer every invariant Selmer class descends. Away from 3 use the [unramified and bad-prime conditions](../unbounded/README.md#proof--local-blocks-and-descent). At 3 the local Kummer group is a single length-three block whose fixed line is the rational local image. Thus the dimension of the fixed space is two, so the whole group has dimension at most six by $(\sigma-1)^3=0$. Rank six attains this bound and the cubic 3-primary Sha vanishes. For comparison the [finite-layer test](../unbounded/README.md#the-finite-layer-test) at $n=2$ gives Selmer dimensions six on 119323 and eight on 424099, hence Sha 3-torsion dimensions zero and two. The two towers already differ at $L_2$.

## Replay

From the repository root with Python 3.10+, C++17 and PARI/GP 2.19.1 run

~~~sh
sh research/signed/tower424099/check.sh "$(command -v gp)"
sh research/signed/tower424099/check.sh "$(command -v gp)" --full
gp -fq research/signed/tower424099/search.gp
~~~

The first two commands include the three parallel studies. The full option adds class certification, the direct signed rows and the deeper root comparison. The last command is optional.

For discovery we also used [a floating-point diagnostic](diagnostic.cpp) of the primitive cubic twist. It sums the CM coefficients using $x$ odd and $y$ even in $x^2+y^2$, choosing the sign with $x+y\equiv1\bmod4$. The columns are the twist, absolute central sum and absolute antisymmetrized derivative sum. The latter uses the exponential integral with a cutoff at 35 scaled units and numerical interpolation. It was small on 119323, 273547 and 424099. No proof uses a floating-point zero.

~~~sh
c++ -O3 -std=c++17 research/signed/tower424099/diagnostic.cpp -o /tmp/atlas-derivative
/tmp/atlas-derivative 323 299 119323 273547 424099
~~~
