# 14.3 · What survives the signed determinant?

Vela synthesis · `codex/vela-14-synthesis` · fetched base `94c075254c095688cd3ea72c743ee67e5414c99a`

**The raw cubic is forced by the two reflection laws. After centering, the quartic has valuation 0, 1, 2 on $E_{299}, E_{154}, E_{257}$ respectively.** We also compare against the analytic quadratic vector itself. This gives a determinant with an exact leading cancellation and allows a conclusion about its higher zeros without assuming BSD or a regulator formula.

## Two comparisons

Use the [14.1 conventions](../atlas/README.md) on $E_d:y^2=x^3-d^2x$ at 3. Write $Y=1+T$, $F^\pm=\sum_{j\ge2} a_j^\pm T^j$ for Pollack's signed functions and $A=(a_2^+,a_2^-)$. Use the least real period and generator 4 throughout. For two vectors put $[v,w]=v^+w^- - v^-w^+$. Let $R$ be the signed height pair on the stated point lattice.

[Signed reflection](../reflection/README.md#signed-reflection-and-the-cubic-term) gives
$$
 H_+=h+3/4,\qquad H_-=h+1/4,\qquad 4^h=\pm N^{-1}\in1+3\mathbf Z_3
$$
for curve conductor $N$. Thus $a_3^\pm=(H_\pm/2-1)a_2^\pm$. The raw series $\delta=[F,R]$ satisfies
$$
 4[T^3]\delta = a_2^+ R^-+2(H_- -2)[T^2]\delta .
$$
In particular even an exact quadratic tie generally leaves a nonzero cubic. To remove the reflection factors use
$$
 W=Y+Y^{-1}-2=T^2/Y,\qquad
 C^\pm(W)=Y^{-H_\pm/2}F^\pm(T)=\sum_{j\ge1}c_j^\pm W^j .
$$
Then $c_1=A$ and $c_2^\pm=a_4^\pm-\binom{H_\pm/2-1}{2}a_2^\pm$. We measure
$$
 D_R=[C,R],\qquad Q=[C,A].
$$
The first uses arithmetic data. Its linear coefficient in $W$ is zero to the checked precision. The second has $[W]Q=0$ identically. If $A=uR$ then $Q=uD_R$. We do not assume that equality for any twist. The quartic comparison uses $[W^2]$, which equals $[T^4]$ when the linear coefficient in $W$ vanishes.

## Eight curves

All entries after $d$ are residues modulo $729$ in plus, minus order. The full [transcript](replay.txt) reports the raw series through $T^8$ with variable absolute precision, both centered series through $W^4$ and the determinants. Each quadratic determinant vanishes modulo 729.

| $d$ | $A$ | $R$ | Raw cubic | $[W^2]D_R$ | $[W^2]Q$ |
|---:|---:|---:|---:|---:|---:|
| 299 | (444,67) | (111,199) | 219 | 337 | 619 |
| 154 | (393,166) | (687,203) | 444 | 186 | 30 |
| 257 | (354,368) | (354,368) | 492 | 612 | 612 |
| 323 | (207,276) | (234,69) | 108 | 630 | 333 |
| 674 | (435,279) | (582,504) | 135 | 381 | 33 |
| 866 | (441,285) | (585,507) | 675 | 363 | 726 |
| 34 | (47,69) | (388,399) | 132 | 127 | 254 |
| 793 | (138,455) | (399,296) | 6 | 492 | 510 |

In the first three rows $A^-$ and $R^-$ are units and $3\mid A^+, R^+$. Thus $Q\bmod3$ and $D_R\bmod3$ are unit multiples of the centered plus series. Their first unit degrees in $T$ must be $4,6,8$. This explains why that test alone supplies no new higher-order height evidence. For $323,674,866$ **both** regulator entries are divisible by 3 and one is divisible exactly once. The whole unscaled determinant reduces to zero. A primitive comparison divides the regulator by three and loses a trit. The [Lean certificate](../formal/README.md) covers the first three cases and 323 on supplied inputs.

There is no general rule here assigning a quartic valuation from $\lambda^+$ alone. For example, $d=323$ and $154$ both have $\lambda^+=6$, but the unscaled centered arithmetic quartics have valuations two and one. In that comparison the common factor in the regulator matters.

## Exact finite layers and higher zeros

For the three focus curves, write $q_j=[W^j]Q$. The last lines of [the calculation](replay.txt) use exact finite layers and the conductor alone. The point and overconvergent computations are unnecessary for this part.

| $d$ | $q_2$ | $q_3\bmod9$ | $q_4\bmod3$ | $v_3(q_2)$ |
|---:|---:|---:|---:|---:|
| 299 | $7\bmod9$ | 7 | 1 | 0 |
| 154 | $3\bmod9$ | 4 | 2 | 1 |
| 257 | $18\bmod27$ | 6 | 1 | 2 |

Under the [bounded interpolation assumptions](../../cyclotomic/vela/README.md#which-series), these residues determine the additional zeros of $G=Q/W^2$ in $|W|_3<1$. Apply [Weierstrass preparation](https://swc-math.github.io/aws/2018/2018SharifiNotes.pdf#page=17) to $G$. Its distinguished degree is $0,1,2$ respectively. Substituting $W=3z$, dividing by $3^{v_3(q_2)}$ and reducing modulo three gives, in order,
$$
 1,\qquad 1+z,\qquad 2+2z+z^2.
$$
All later terms drop out by integrality. The linear and quadratic reductions have simple roots, and the quadratic has no root over $\mathbf F_3$. Hensel lifting accounts for the entire distinguished degree. Hence $E_{299}$ gives no additional zero, $E_{154}$ gives one with $W\equiv6\bmod9$, and $E_{257}$ gives two conjugate zeros over the unramified quadratic extension, each of valuation one. These are zeros of the **analytic determinant** in $W$. They need not be common zeros of the signed L-functions. No interpretation as rational points or derived heights has been established.

A separate consequence concerns each signed branch. The minus series divided by $T^2$ is a unit in all three cases. The plus series divided by $T^2$ has constant coefficient of valuation one and distinguished degree $2,4,6$ respectively. Its distinguished polynomial is Eisenstein, so each of its roots has valuation $1/2,1/4,1/6$ respectively. In particular the signed pair generates $(T^2)$ for each of these three curves. The same ideal argument applies to all 35 atlas rows with a unit quadratic coordinate.

**A distinction for future common-zero tests.** For 674 and 866 the pair cannot generate $(T^2)$, since both quotients by $T^2$ lie in $(3,T)$. Their greatest common divisor is nevertheless $T^2$ up to a unit. To see this, remove $W$ from each centered branch. On 674 the remaining two series each have distinguished degree one in $W$, with constant valuations 1 and 2. Their roots have distinct valuations. On 866 the plus branch has distinguished degree one with root valuation 2 and the minus branch has an Eisenstein quadratic with root valuations $1/2$. Again the roots are disjoint. A common nonzero root in the open $T$ disk would give a common nonzero root in the open $W$ disk. There is no common factor 3 since each branch has a unit coefficient. By preparation this settles the gcd on **37 of the 38** curves under the same inputs, without a rank-growth assertion. Only 323 needs a further test.

### Why the finite precision suffices

In the [layer notation](../atlas/README.md#how-finite-layers-detect-the-first-unit), write $P_n=F+TD_n U$. Because $F$ vanishes through degree one,
$$
 \widetilde P_n=P_n-\frac{P'_n(0)}{D_n(0)}TD_n\equiv F\pmod {T^2D_n}.
$$
Here $P_n$ denotes the quotient already expressed in $T$. The corrected multiplier is integral by the input congruence. Each factor $\Phi_{3^i}(1+T)$ is divisible by three below degree $2\cdot3^{i-1}$. Consequently the usable trits for degrees two through eight are

| Layer | Sign | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 5 | plus | 3 | 3 | 2 | 2 | 2 | 2 | 2 |
| 6 | minus | 3 | 3 | 3 | 3 | 3 | 3 | 2 |
| 7 | plus | 4 | 4 | 3 | 3 | 3 | 3 | 3 |

An initial attempt to use three trits throughout layer five failed at degree four. The factor $\Phi_3$ costs a trit there. The distinction is essential for $E_{257}$, whose quartic requires layer seven. The matrix entries for conversion to $W$ are integral binomials. We recover $c_j^\pm$ successively by subtracting the earlier $c_t^\pm\binom{H_\pm/2-t}{2j-2t}$ from $a_{2j}^\pm$. The exact branch finds $h\bmod729$ by enumeration. In the binomials used here the denominator has valuation at most two, leaving at least four trits in those multipliers. Thus the table of $q_j$ survives arbitrary integral tails at the stated layers.

## Computation and limits

[compare.gp](compare.gp) takes explicit independent point candidates on each curve, checks the PARI rank interval, model and root number, and computes both sides at working precisions 16 and 19. It checks the regulator is unchanged to eight trits after `ellsaturation` through primes below seven. We make no assertion of full global saturation. The regulator conversion is the [Chapter 13 matrix](../../cyclotomic/regulators/README.md#independent-normalization) applied to `ellpadicregulator` and divided by $\log_3(4)^2$. As a finite check, $A$ agrees through eight trits with $2\prod c_v/\#E(\mathbf Q)_{\rm tors}^2$ times $R$ on the stated lattices. This alone does not determine $\Sha$ or the exact unit.

For the analytic side, take `mspadicseries` on the twisted level-32 symbol. Write $\Delta$ for the fundamental discriminant, $e=(\Delta/3)$ and $w=\sqrt{\Delta/d}$. For the two returned Frobenius coordinates apply multipliers $3/w,-3e/w$ and divide by $\prod_i (\Phi_{3^i}(1+T)/3)$, even indices for plus and odd for minus. This follows the [Pollack splitting](../../cyclotomic/normalization/README.md#which-signs). Twisting by an unramified quadratic character replaces the Frobenius root $\alpha$ by $e\alpha$, hence the second coordinate changes sign when $e=-1$. The [rank-one controls](../../cyclotomic/continuation/controls.md) test that choice. The ordinary modular-symbol rows for the twisted curve already include this action.

The script checks the lower two coefficients are zero to at least ten trits before putting in the theoretical double zero. It truncates the logarithm factors at the working precision. For $i>n$, the coefficient of degree $1\le j\le8$ of the normalized factor has valuation at least $n-1-v_3(j)$ by the binomial formula. In this range only the factors for $i=1,2$ can have nonintegral coefficients and each occurrence costs at least two degrees. Inverting the products through degree eight therefore costs at most four more trits. This leaves ample margin for the displayed cutoffs. The two PARI routes share the base symbol. The numerical precision check does not certify the PARI implementation. The [independent Python audit](../atlas/audit.py) uses a separate Manin solver.

**Follow-up.** The [38-curve comparison](../quartic/README.md) tests the earlier extrapolation. The [14.7 argument](../cubic/README.md) resolves the two precision ties recorded below and finishes the gcd classification.

## A simultaneous delay at a cubic character

The same calculation raises a specific question for 14.7. On $E_{323}$ the entire level-one row is zero. Put $z^2+z+1=0$ and $t=z-1$, so $W(t)=-3$ and $v_3(t)=1/2$. The layer congruence gives $F^+(t)=0$ exactly. Do the two signs share this zero?

[contact.gp](contact.gp) evaluates $\Theta_n'(z)$ from three sums $s_i=\sum_{j-1\equiv i\bmod3}j[Y^j]\Theta_n$. The [transcript](contact.txt) prints $n$, $(s_0,s_1,s_2)$, the raw quotient value or derivative in the basis $1,z$ (printed as $1,x$), and its valuation. At $z$ every factor $\Phi_{3^i}$ for $i>1$ equals 3. Write $e_n=(-1)^{\lfloor n/2\rfloor+1}$. For odd $n$ the row vanishes at $z$ so $P'_n(t)=e_n\Theta'_n(z)/3^{\lfloor n/2\rfloor}$. For even $n$ divide out the simple zero in $B_n$ to get $P_n(t)=e_n\Theta'_n(z)/((2z+1)3^{n/2-1})$.

Use the same linear correction as above, with multiplier $e_n\sum_i s_i/3^n$. It is 1032 at $n=9$ and 1924 at $n=10$. The corrected derivative and value are
$
 \widetilde P'_9(t)=11178z+195858,\qquad
 \widetilde P_{10}(t)=1338444z+2723544 .
$
The valuations are $11/2$ and 6. These equal the available precision bounds from $t^2 D'_9(t)$ and $t^2 D_{10}(t)$ respectively. Thus
$
 v_3((F^+)'(t))\ge11/2,\qquad v_3(F^-(t))\ge6 .
$
The prime denotes the derivative with respect to $T$. The calculations do **not** prove either quantity is zero. This is a useful test for future work on common factors because both finite remainders vanish to the full available precision.

## Reproduce

From the repository root run `gp -fq -s 2048M research/signed/determinant/compare.gp` and compare to [replay.txt](replay.txt), or run the [combined checks](../README.md#reproduce). A 512 MB PARI stack overflowed on the larger twists. Use the stated stack for the full replay.
