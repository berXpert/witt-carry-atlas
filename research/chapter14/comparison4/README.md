# Cycle 4, task 2 · Two unramified classes invisible in ordinary Selmer

Vela · `codex/vela-14-comparison4` · reviewed base `9d9c92b8d38f5128412706124c38d364ac037da8`

**C14.91.** At conductor $98\,086\,774\,389\,245\,689\,616$ the ordinary rational 3-Selmer dimension is zero, yet the rational unramified dimension is two. The full split and Tamagawa weights are both 28 and the two signed degrees are 30. Thus the [C14.80 dichotomy](../comparison2/README.md) gives equality on both signs even though no ordinary class supplies the lower bound.

## What a vanishing certificate would require

Use the [C14.60–61 conventions](../../signed/boundsreview/README.md#statements) for a good trace-zero curve at 3. Assume matching full sets, $r=\#P$, and analytic excess two on a sign with the signed inequality. Write $W$ for the local ordinary condition and $U$ for the unramified one away from 3. Keep ordinary Kummer at 3 throughout this rational test. Let $D$ impose $U+W$, $I$ impose $U\cap W$, and write $i=\dim I$, $u=\dim U_0$. By [Greenberg–Wiles and local duality](../../signed/generaltransport/README.md#global-comparison-and-the-early-obstruction), $\dim D=r+i$. The map
$$
D\longrightarrow\bigoplus_{\ell\in P}(U+W)/U
$$
has kernel $U_0$ and the target has dimension $r$. Vanishing is equivalent to this map being an isomorphism. It requires $i=0$, injectivity of the ordinary tame map, $d_0\le r$ and $d_0\equiv r\bmod2$ by C14.80. If $d_0=r$ and the ordinary map has rank $r$, these conditions suffice because $D$ then equals the ordinary group. When $d_0<r$, a vanishing certificate must also account for classes outside the ordinary group. A nonzero $U_0$ forces $u=2$ by parity and the signed inequality.

For nonempty $P$ put $n=1+\log_3\max_P h_\ell$. This is the first layer by which every mark has experienced an unramified cubic step. All of $D$ restricts into the ordinary group there by the [local obstruction calculation](../../signed/boundsreview/README.md#all-reduction-types). Torsion vanishing gives an injection into the invariants. With full 3-adic image, the [primitive Fitting argument at 4720](../comparison3/README.md#certifying-the-rational-group) therefore gives
$$
u\le r+i\le v_{\zeta-1}(\Theta_n(\zeta)),\qquad \operatorname{ord}(\zeta)=3^n,
$$
with infinite bound for zero evaluation. Indeed specialize the ordinary dual over the group ring to $\mathbf Z_3[\zeta]$ via a generator mapping to $\zeta$. Its reduction modulo $\zeta-1$ is dual to the residual invariants, and its length is bounded by the valuation by [Kim–Kurihara, Theorem 1.14(ss)](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=9). This length bound alone cannot certify $u=0$ at excess two when $r\ge2$.

## A test with no ordinary classes

Start with $A:y^2=x^3+4x-1$, points $P_1=(1,2)$ and $P_2=(5,12)$. In homogeneous coordinates let $F=x^3+4xz^2-z^3-y^2z$. Take $t=-2661$ in
$$
 F+t(-12x^2z+9xz^2+16z^3-3xy^2)=0 .
$$
The parenthesis is the Hessian determinant divided by eight. The [common flex argument](../../signed/degree30/README.md#why-the-levels-are-related) identifies the two 3-torsion modules over $\mathbf Q$ with origin $(0:1:0)$. Put $z=1-3tx$ in this equation, giving $y^2=f(x)$. If $D_f$ is the cubic leading coefficient, scale both coordinates by $D_f$ to get a monic cubic. Minimization gives
$$
E:y^2=x^3-98820772688347457x+6035170327536114367045463 .
$$

Both curves have good trace zero at 3, additive reduction at 2 with Tamagawa number one, and nonsplit $I_1$ at 283. The last supplies [full 3-adic image](../../signed/fixedrank/README.md#an-infinite-rank-two-family) on each via inertia and local irreducibility at 3. The conductor of $A$ is $4528=2^4\cdot283$. The conductor ratio is the product of the following new primes.

| Prime | Type on $E$ | Rational Tamagawa number | Weight counted |
|---:|---|---:|---:|
| 23 | nonsplit $I_3$ | 1 | 0 |
| 479 | split $I_3$ | 3 | 1 |
| 1966258826891 | split $I_3$ | 3 | 27 |

The flex identification carries the ordinary rational Selmer group of $A$ to $U_0(E)$. Away from 3 all Kummer conditions on $A$ are unramified by the component calculation. At 3 both curves have good reduction and the isomorphism on generic 3-torsion extends to their finite flat kernels over $\mathbf Z_3$ by [Raynaud's uniqueness as used by Česnavičius](https://arxiv.org/pdf/1301.4724#page=11), since $1<3-1$. The flat Kummer sequences identify the local images with flat cohomology of these kernels. Indeed torsors under the good models have a point on the special fibre by Lang and it lifts by smoothness. This comparison uses only the rational base at 3.

At the split marks the good reduction tests on $A$ give the following. Multiply each reduced point by one third the group order, which has exactly one factor of three, and use the image of $P_2$ as basis.

| Prime | Group order | $P_1$ | $P_2$ |
|---:|---:|---:|---:|
| 479 | 456 | 1 | 1 |
| 1966258826891 | 1966256649807 | 0 | 1 |

This proves independence modulo three. The real plus symbol on $A$ gives first row $(2,-1,-1)$ of order two modulo three. By the [ordinary Fitting bound](../../signed/boundsreview/README.md#analytic-comparison-and-signs), $d_1(A)\le2$. Restriction gives $d_0(A)\le2$, hence the points span and $u(E)=2$.

Each local unramified space at these marks is a line by good reduction on $A$ and the group orders. On $E$ its intersection with the ordinary condition is zero since the [local change](../../signed/boundsreview/README.md#split-multiplicative-case-checked-directly) has codimension one. Hence the displayed invertible matrix gives $I=0$. Now $\dim D=r=2$ and $D=U_0(E)$. Every ordinary class would belong to $I$, so **$d_0(E)=0$**. This also certifies rational rank zero. No search for rational sections on $E$ is needed.

## Degrees and first eligible layer

Twice the PARI plus vector for $A$ is integral on the path generators and evaluates to $-1$ from infinity to $13/4528$, a closed path. The [period and full Hecke comparison](../../signed/lowerreview/README.md#2-lattice-and-degeneracy-maps) applies. In [absolute-symbol transfer](../../signed/degree30/README.md#transfer-on-absolute-modular-symbols) the old bad operators match directly, zero at 2 and $-1$ at 283. Thus the same argument works with the retained multiplicative prime. The new factors are $1-a_p(E)Y^{-j_p}$ with $4^{j_p}\equiv\pm p\bmod3^{n+1}$ and $Y=1+T$. The raised rows have orders below $3^n-1$, so a relative constant cannot affect them and their absolute classes are nonzero.

| Layer | Old raw order | Raised raw order | Opposite degree | Primitive raw precision |
|---:|---:|---:|---:|---:|
| 4 | 22 | 50 | 20 | 54 |
| 5 | 62 | 90 | 60 | 162 |

Both degrees are therefore 30 by [C14.78](../../signed/lowerreview/README.md#3-relative-normalization-and-the-precision-test). The first killing layer is 4. The order 50 is below the ramification index 54, so $v_{\zeta-1}(\Theta_4(\zeta))=50$ exactly. Terms with coefficients divisible by three have valuation at least 54. The resulting upper bound 50 alone cannot distinguish zero from two. The old points and the old Fitting calculation make that distinction independently. With $u=2$ the [signed comparison](../../signed/boundsreview/README.md#statements) forces $\kappa_s=30$ on each sign. This gives no strict gap or unbounded sequence.

## Replay

From the root with PARI/GP 2.19.1, substituting a local executable as needed, run

```sh
/tmp/witt14gp/gp -fq -s 512M research/chapter14/comparison4/check.gp
/tmp/witt14gp/gp -fq -s 512M research/chapter14/comparison3/check.gp
```

The [certificate](check.gp) checks the displayed arithmetic, old layer 1 and transfers at 4 and 5. The [4720 control](../comparison3/README.md) returned primitive norm 27 and raw orders 5 and 9 at layers 2 and 3. Neither uses Fourier accumulators. The upper symbols here are transferred modulo three, with no direct computation at the large level. The proof uses external results and is outside Lean.

For the fixed parent, a preliminary integer screen at $t=3a$ from $a=-100$ through $-16$ gave smaller weights including $(3,1)$ at $t=-48$. At those weights the expected layer-two raw order 8 exceeds the primitive precision 6. To test an exact primitive valuation the second screen started at $a=-1000$ and stopped at $-887$, requiring two split marks congruent to $-1$ modulo 3, independent projections with exactly one factor of three in the good orders, maximum weight 27 and the conductor and trace checks above. The replay verifies only the witness. No minimality is asserted.
