# 14.3 · Four trits from nontrivial character values

Vela · `codex/vela-265-1003` · fetched base `feb4bd5e4042de4f76478a8ae7033e3a222709a5`

**The first four normalized differences vanish, and the fifth digit is 1 on both twists.** A finite character trace recovers this result from the signed layers through 9 and 10 and **one** independent quadratic coefficient. The calculation takes no fourth moment or quartic coefficient as input. Under [bounded signed interpolation](../atlas/README.md#how-finite-layers-detect-the-first-unit) it also distinguishes the zero patterns. The centered determinant has one additional zero on $E_{265}$ and two on $E_{1003}$ in the open $W$ disk.

## The trace and the missing term

Use the [Atlas centering](../determinant/README.md#two-comparisons) $Y=1+T$, $W=Y+Y^{-1}-2$, $C^\pm=Y^{-H_\pm/2}F^\pm=\sum_{i\ge1} c_i^\pm W^i$. Let $A=c_1=(a,b)$ and $Q(W)=[C(W),A]$, with $[x,y]=x^+y^--x^-y^+$. The previous [conductor criterion](../criterion/README.md) uses the notation $Q$ for our $q_2=[W^2]Q(W)$.

Fix layer $n$, plus for odd $n$ and minus for even $n$. Suppress the sign, put $L=3^n$, $e=\lfloor n/2\rfloor$, $m=n-e$, and set
$$
 B(Y)=\prod_{\substack{i<n,\ i\ge1\\i\not\equiv n\bmod2}}
 (1+Y^{3^{i-1}}+Y^{-3^{i-1}}),\qquad
 Z(Y)=(-1)^{e+1}Y^{-h/2}\Theta_n(Y).
$$
Here $4^h=\pm(32d^2)^{-1}$ in $1+3\mathbf Z_3$. Use the exact [Atlas twist formula](../atlas/README.md), reducing exponents modulo $L$. For every $L$th root $\zeta$,
$$
 Z(\zeta)=B(\zeta)C(W(\zeta)).
$$
Indeed the opposite-parity factors divide $\Theta_n$. At the remaining roots interpolate the signed quotient. Centering each factor subtracts $3^{i-1}$ from its exponent. The sum of those exponents is $-3/8$ for odd $n$ and $-1/8$ for even $n$ modulo $L$, canceling $(H_\pm-h)/2$. At $\zeta=1$ both sides vanish.

For $j\ge1$ define exact traces over all nontrivial $L$th roots
$$
 G_j=-3^{-e}\sum_{\zeta\ne1}\frac{Z(\zeta)}{W(\zeta)^j},
 \qquad R_j=-3^{-e}\sum_{\zeta\ne1}\frac{B(\zeta)}{W(\zeta)^j}.
$$
The missing term gives the recursion
$$
 \boxed{c_j\equiv G_j-\sum_{i=1}^{j-1}c_i R_{j-i}\pmod{3^m}.}
$$

To prove it take the integral series $B(C-\sum_{i<j}c_iW^i)/W^j$ in the cyclic group ring $\mathbf Z_3[Y]/(Y^L-1)$. The series converges since $Y-1$ is nilpotent modulo 3. Its sum over **all** the roots is $L$ times the identity coefficient. At the omitted root the value is $B(1)c_j=3^e c_j$. Moving the nontrivial terms to the other side and dividing by $3^e$ proves the formula. The summands need not be integral separately.

If $c_i$ is known through $p_i$ trits, keep
$$
 p_j=\min\big(\{m\}\cup\{p_i+v_3(R_{j-i}):1\le i<j\}\big).
$$
For the quartic, $v_3(R_1)=-1$ on all five plus layers and zero on all five minus layers in the [trace table](traces.txt). The first trace at layer 10 already gives $b\bmod243$. The plus sign needs $a\bmod729$, one trit beyond what layer 9 alone supplies. We obtain this by the [second log moment](anchor.py) on the level-96 lift. This trades the earlier raw plus layer 11 for a lower-order moment. A single cubic character does not suffice.

## The separating trit

Both $a,b$ are units. Thus $q_2/(ab)=c_2^+/a-c_2^-/b$. The following columns give the two ratios reduced at each successive precision using the trace formula.

| Layers | Modulus | $265$ plus | $265$ minus | $1003$ plus | $1003$ minus |
|---|---:|---:|---:|---:|---:|
| 1, 2 | 3 | 1 | 1 | 0 | 0 |
| 3, 4 | 9 | 4 | 4 | 6 | 6 |
| 5, 6 | 27 | 22 | 22 | 6 | 6 |
| 7, 8 | 81 | 49 | 49 | 60 | 60 |
| 9, 10 | 243 | 211 | 130 | 60 | 222 |

* On **265**, the normalized linear terms of $C^\pm/W$ are units agreeing through four trits.
* On **1003**, both terms vanish modulo 3. After dividing by 3 the units agree through three more trits.

The differences $211-130$ and $60-222$ are both $81\bmod243$. In both cases $ab\equiv1\bmod3$. Thus $q_2\equiv81\bmod243$. As a separate check, the old raw and conductor contributions $(\Delta,K)$ are $(70,11)$ and $(94,230)$ modulo 243. All four are units. This explains the common four-trit gain in the raw comparison and the different gains after removing the common valuation in centered coordinates.

### Sharpness for these inputs

With $A$ fixed, even all the same-parity primitive values through $n$ cannot in general give a sixth quartic trit at $m=5$. Put
$$
 D(Y)=\prod_{\substack{1\le i\le n\\i\equiv n\bmod2}}
 (1+Y^{3^{i-1}}+Y^{-3^{i-1}}).
$$
This is a polynomial in $W$ with constant $3^m$. Multiplying one centered branch by $1+tWD$ preserves its leading term, reflection, all its tested primitive values and its ideal. The quartic changes by $3^mt c_1$, so $q_2$ changes by $\pm3^mtab$. With four layers per sign, one can already vary the fifth digit this way. Also the **unanchored** plus branch can be multiplied by $1+tD$ at $n=9$. This preserves $a\bmod243$ but changes $c_2^+$ modulo 243 for unit $t$. Indeed $[W]D=3^4\sum_{i=1,3,5,7,9}3^{2(i-1)}$ has valuation four. These variations establish limits for bounded reflected series given the stated data. They need not be genuine twists. The test leaves open a uniform arithmetic explanation for why these twists satisfy the four congruences.

## Distinct zero patterns

Set $f=(C^+/W)/(C^-/W)=\sum g_iW^i$. The denominator is a unit. Then $Q=b C^-(f-f(0))$. Neither signed branch has any further zero in the open disk. Continuing the trace recursion through $j=5$ gives trit counts $(6,5,4,3,2)$ and $(5,5,5,4,4)$ on the two signs. The [output](replay.txt) gives the following residues.

| $d$ | $(q_2,q_3,q_4,q_5)$ modulo $(243,81,27,9)$ | $(g_1,g_2,g_3,g_4)$ at the same moduli |
|---|---|---|
| 265 | $(81,28,5,2)$ | $(81,43,25,6)$ |
| 1003 | $(81,57,23,8)$ | $(81,21,26,5)$ |

Apply [the preparation argument](../determinant/README.md#exact-finite-layers-and-higher-zeros) to $Q/W^2$ and $f'$ over $\mathbf Z_3$. All later coefficients are integral, so the first unit coefficients give the exact counts with multiplicity.

* **265.** Both series have distinguished degree one and constant valuation four. Each has one simple root of valuation four.
* **1003.** For $Q/W^2$ the valuations start $(4,1,0)$. Its two slopes give simple roots of valuations three and one, both rational over $\mathbf Q_3$. For $f'$ the valuations start $(4,1,1,0)$ since differentiation multiplies $g_3$ by 3. Its lower polygon joins $(0,4),(1,1),(3,0)$. One root has valuation three and the other two form a ramified quadratic pair of valuation $1/2$. A single root at a given valuation is rational by Galois invariance. The half-integral valuation forces the quadratic pair to be distinct conjugates.

These are zeros of the determinant and critical points of the ratio. The common signed factor on each twist remains $T^2$ up to units.

## Reproduction

Run from the repository root with Python 3.10+ and C++17. The GP argument is accepted for the chapter driver. The computation here does not run GP.

~~~sh
sh research/signed/fourtrits/check.sh
sh research/signed/fourtrits/check.sh gp --full
~~~

The short run reads [anchors](anchors.txt) and [traces](traces.txt), checks the recursion and compatibility, then compares with the archived PARI series. Each trace row lists $d,n,G_1,\ldots,G_k,R_1,\ldots,R_{k-1}$ for $k=2$ through layer eight and $k=5$ at nine and ten.

The full run regenerates both inputs. [anchor.py](anchor.py) uses only the square of the logarithm and the plus coordinate of the [earlier moment lift](../unit-tests/README.md#independent-implementation), with the same degree 20, modulus $3^{13}$, log cutoff 14 and guard bounds. The twist multipliers after including the quadratic test are $1/8,1/16$. The analytic anchor and the finite layers share the level-32 Manin solver.

[rows.cpp](rows.cpp) evaluates the continued fractions using the [Atlas twist kernel](../atlas/audit.py). The scaled table is four times the base symbol, giving divisors two and four in the two layer rows. Here $3^{n+1}\le177147$, $\Delta\le4012$, so each translated numerator is below $2\cdot177147\cdot4012$ and the paths have fewer than 50 steps by the Fibonacci bound. With entries of magnitude at most two and fewer than 4012 terms the integer sums fit signed 32 bits. Fraction inputs use signed 64 bits.

[trace.py](trace.py) computes exact rational traces with integer arithmetic. In cyclic coefficient arrays, multiplication by $W$ takes $h_j$ to $h_{j+1}-2h_j+h_{j-1}$. Remove the mean and invert this second difference by two summations for each division by $W$, setting the solution's mean to zero. Specifically for a zero-sum row $r$ the first partial sums $s_j$ have $s_{L-1}=0$. The increments $Ls_j-\sum s_i$ sum to zero and their cyclic differences are $Lr_j$. Accumulating these increments and subtracting the mean solves $Wh=Lr$. Thus the nontrivial values are divided by $W$ after tracking the factor $L$. The missing character stays zero. Multiplying the identity coefficient by $L$ gives the required trace without numerical roots of unity.
