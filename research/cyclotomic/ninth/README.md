# 13.18 · Kummer degree, strict division and the ninth level

Vela integration · `codex/vela-13-18` · fetched base `e1b743182bff06769c4e661ed84961404f71afc1`

**The discrepancy has root degree one over the strict division field through $3^9=19683$.** We obtain an exact test at a single suitable split prime for its degree at any given level. An infinite-field argument shows that a nontrivial degree would then triple at every subsequent step. We do **not** prove $d_r=o(3^r)$ along an unbounded sequence. The value $u=2$ remains open.

| Approach | Result | Limitation |
|---|---|---|
| [Ramification](../rootdegree/README.md) | Under the global point identity the local conductor exponent is $2d_r^2/9$ for $d_r>1$. | An explicit alternative point product agrees for nine levels and still has linear degree growth. |
| [Primitive directions](../sublinear/README.md) | On at least two thirds of detecting primes the minimal annihilator degree is at least $4d_r/27$. It is always at most $d_r$. | The finite covariance argument gives no sublinear upper bound. |
| [Lean](../degreeformal/README.md) | An integral annihilator of any degree with small coefficient mass and $3\nmid f'(1)$ would force equality at a full-order detector under the arithmetic inputs. | The proof starts from the folded coefficient condition. Constructing such polynomials at unbounded levels remains open. |
| [New split computation](replay.txt) | At $r=9$ the odd exponent is $16013$, the Robert exponent is $5332$ and the normalized square is $6199$ modulo $19683$. | This gives a fixed saving of $19683$ at every higher level. |

## An exact degree test at one split prime

Use $m=3^r$, $N=3m$, $L_r=\mathbf Q(i,E[N])$, $S_r=Q-a_rP$, $a_r=e(Q)/e(P)\bmod m$, and $J_r=L_r(m^{-1}S_r)$. Write $T$ for a Gaussian generator of $E[N]$, $B=3T$, and $M_{B,X}$ for the Miller class of the point $X$. In the [finite projection notation](../density/README.md#two-projections-at-a-single-level), $C_T$ is the unweighted product, $U_T$ the weighted product and $b_r$ the exponent predicted by the rational pole action in the odd normalization. Set
$$
 \Delta_T=U_T M_{B,P}^{b_r},\qquad d_r=[J_r(\Delta_T^{1/m}):J_r].
$$
No sign or height comparison with $u$ is needed in this section.

Take a good prime splitting in $L_r$ where the two Miller columns for $P,Q$ are independent modulo $m$. At a place above it take the symbols $z\mapsto z^{(p-1)/m}$ and use disjoint representatives. Assemble the following pairs in $\mu_m^2$, evaluated at the two torsion directions $T,iT$:
$$
 \mathbf c=(\langle C_T\rangle,\langle C_{iT}\rangle),\qquad
 \mathbf z=(\langle\Delta_T\rangle,\langle\Delta_{iT}\rangle),\qquad
 \mathbf s=(\langle M_{B,S_r}\rangle,\langle M_{iB,S_r}\rangle).
$$
For any positive integer $w$,
$$
 \boxed{\quad d_r\mid w\quad\Longleftrightarrow\quad
       \mathbf c^w=1\ \text{and}\ \mathbf z^w\in\langle\mathbf s\rangle.\quad} \tag{1}
$$
In particular the degree is the least common multiple of the order of $\mathbf c$ and the order of the image of $\mathbf z$ in the quotient by $\langle\mathbf s\rangle$. The finite descent of 13.17 tested the special case of a trivial first projection and a prescribed pair of point coefficients. Formula (1) covers nonzero projections and arbitrary root degrees.

**Necessity.** The kernel of restriction of multiplicative classes from $L_r$ to $J_r$ is
$\operatorname{Hom}(\operatorname{Gal}(J_r/L_r),\mu_m)$ by Kummer theory. The [joint translations](../onesided/README.md#a-pole-prime-with-a-primitive-residue-test-at-every-level) identify this Galois group with $E[m]$. The perfect Weil pairing identifies the kernel with the classes $M_{Y,S_r}$ for $Y\in E[m]$. Indeed the [Miller description](../local/README.md#from-the-artin-functional-to-a-power-test) gives precisely those characters. The involution fixing $T$ and conjugating $i$ fixes $\Delta_T$, hence if $d_r\mid w$ the unique $Y$ representing $\Delta_T^w$ is fixed. Therefore $Y=lB$ for some $l$ modulo $m$. Conjugating by $i$ gives the same multiplier in the second direction.

Conjugate the resulting identity $\Delta_T^w=M_{B,S_r}^l$ by the real scalar $-2$. By [covariance](../sublinear/README.md#covariance-with-the-unweighted-term-retained) the left side becomes $\Delta_T^{-2w} C_T^{-2w}$, whereas the right side becomes $M_{B,S_r}^{-2l}$. Cancellation proves $C_T^w=1$ already over $L_r$ since $m$ is odd. This also holds at $iT$.

**Sufficiency.** Let $Z$ be the [single-level corestriction class](../density/README.md#two-projections-at-a-single-level) over the degree-$m$ cyclotomic layer, and let $D$ be its weighted derivative operator. By finite duality, the 3-descent and generation of the local point quotient by $P$, the corestriction of $wZ$ to $\mathbf Q$ is a rational point class. Its two symbols are $\mathbf c^w$. If they vanish, injectivity of the split matrix makes that corestriction zero. Thus $wDZ$ descends by inflation–restriction and is also a rational point class. Now $\Delta_T^w$ and its conjugate are the two Miller evaluations of a single rational point class, incorporating the prescribed $wb_rP$ term. If $\mathbf z^w=\mathbf s^l$, the same matrix forces this class to be $lS_r$. It vanishes over $J_r$. This proves (1). Suitable primes exist by prescribing independent translations of $m$-division points of $P,Q$ over $L_r$ and applying Chebotarev to the joint division field.

## Passing to the infinite tower loses no order

Choose generators with $T_r=[-3]T_{r+1}$. Then $\Delta_{T_{r+1}}$ restricts in precision to the class of $\Delta_{T_r}$ over $L_{r+1}$ modulo $3^r$th powers by [distribution, pairing and alternating prediction](../density/README.md#passing-the-finite-bound-up-the-tower). Put $L_\infty=\bigcup L_r$, $J_\infty=\bigcup J_r$ and write $G_F$ for the absolute Galois group of $F$. These are nested fields since $S_{r+1}-S_r$ is a multiple of $3^rP$. The compatible Kummer characters give
$$
 \chi:G_{J_\infty}\longrightarrow\varprojlim\mu_{3^r}=\mathbf Z_3(1).
$$
Its reduction at $r$ has **exact order $d_r$**, even before using the global point comparison.

To check this, suppose the $w$th power of the level-$r$ character is trivial on $G_{J_\infty}$. Before restricting, it is defined on $G_{L_r}$. On $G_{L_\infty}$ it thus factors through $\operatorname{Gal}(J_\infty/L_\infty)=T_3E$. Indeed one can take both division towers of $P,Q$ over $L_\infty$ and project their translations by $(v_P,v_Q)\mapsto v_Q-(e(Q)/e(P))v_P$. The joint Kummer surjectivity holds over $L_\infty$ by the same central $-1$ argument modulo 3 and lifting as at the finite levels. The target $\mu_m$ kills $mT_3E$, so the character vanishes on $G_{J_rL_\infty}$. Its restriction to $G_{J_r}$ now factors through a subgroup of $\operatorname{Gal}(L_\infty/L_r)$.

The real scalar $-1$ preserves $J_r$ and acts trivially by conjugation on that last quotient, since the torsion tower over $\mathbf Q(i)$ is abelian. It fixes $\mu_m$ by its determinant and inverts $\Delta_T$ by oddness and Miller bilinearity. Thus the factored character equals its inverse, and is trivial since $m$ is odd. This proves that every annihilating power over $J_\infty$ already works over $J_r$. The opposite implication is immediate.

The image of $\chi$ is closed. It is zero or $3^h\mathbf Z_3(1)$ for a finite $h\ge0$. Hence
$$
 d_r=1\text{ for all }r
 \qquad\text{or}\qquad
 d_r=3^{\max(0,r-h)}\text{ for all }r . \tag{2}
$$
In particular no intermediate rate of growth can give a subsequence with $d_r/3^r\to0$. The finite evidence gives $h\ge9$ in the second case. To identify the dichotomy with the BSD scalar, use the [point comparison](../rootdegree/README.md#the-intersection-is-exactly-the-maximal-unramified-part) and [signed formula](../strictnorm/README.md#a-vector-identity-at-every-level), which give $d_r=m/\gcd(m,b_r-k_r)$ and $2k_r=u b_r\bmod m$ with $b_r$ a unit. Under these inputs the zero character is equivalent to $u=2$ and otherwise $h=v_3(u-2)$. The proof of (2) alone gives no reason that the character must vanish.

## Ninth-level calculation

The prime $p=27894039013=(1-2N)^2+(2N)^2$ for $N=59049$ was selected by a search for two independent point reductions. We verify primality by trial division, $i=27893802818\bmod p$ by squaring, and $[8m]P,[8m]Q$ by checking exact order three and distinct $x$ coordinates. It follows that $[8]P,[8]Q$ give a basis of $E[N]$ over the integers modulo $N$. Use $T=[8]P$ at the last level. Its $i$-translate gives the second direction since $X^2+1$ is irreducible modulo three.

The [transcript](replay.txt) records 774840978 quartets at the last level. It gives
$$
 \mathbf c=(1,1),\qquad
 (\langle U_T\rangle,\langle U_{iT}\rangle)=(5989621103,24554272019),
 \qquad
 (\mathbf P\ \mathbf Q)=
 \begin{pmatrix}
 2569066599&7719246473\\
 10621608813&8139644525
 \end{pmatrix}.
$$
The columns are Miller symbols, with componentwise multiplication. The [height prediction](../onesided/split.py) supplied the candidates $(A,C)=(17223,11405)$. The [verifier](verify9.py) checks the product with $\mathbf P^A\mathbf Q^C$ is $(1,1)$ and rejects all eight changes by nonzero pairs of top trits. This proves matrix injectivity because a nonzero kernel would contain a vector of order three. The [strict ladder](../triplication/README.md) gives $x=2954$, $a=11770$, $X_2=51145$, and
$$
 k=A+aC=16013\bmod19683,\qquad
 51145^{256}=41848,\quad 41848^{23204}=28030=(-2)^k\bmod59049.
$$
Thus $k=b_9$ and $\mathbf z=\mathbf s^{-C}$. Formula (1) gives $d_9=1$. The finite point relation also gives the local exponent $k_9=k$ since $S_9$ vanishes in the local point quotient at 3. In particular the [arithmetic mean density](../density/README.md#density-from-the-root-degree) is at least $3^{\min(9,r)-r}$ at every level by (2). This is a uniform finite saving. It is separate from the [54-trit analytic comparison](../numerators/README.md).

For the [shared C++ evaluator](../density/paired.cpp) we replaced per-point divisions by one inversion of the product of the nonzero coordinate differences in each row and a reverse pass. The two odd-function denominators use exponent $m-w$ instead of $-w$. The extra $m$th powers disappear in the residue symbol. The same evaluator still reproduces the [original level-eight transcript](../density/replay.txt) at a different prime. [compare.py](compare.py) checks the strict line relation, alternating reductions and agreement of the two primes through level eight. The two runs share source code and orbit polynomials.

## What would finish the argument

The [finite polynomial comparison](../sublinear/README.md) makes a common $o(m)$ degree bound on a proportion strictly greater than one third of detectors sufficient along an unbounded sequence. With local matching, the nonvanishing of the positive direction sum on such a proportion would even give $d_r\le3$ there. No such nonvanishing theorem has been established. Likewise the [conductor law](../rootdegree/README.md) identifies the required saving with a root-discriminant ratio approaching one under the global projection. A fixed ratio arbitrarily close to one is insufficient. The current results isolate these alternatives and verify a further level. They leave open the arithmetic input ruling out a first failed level.

## Reproduce

Use Python 3.10+, `python-flint==0.9.0`, PARI/GP 2.19.1, the pinned Lean toolchain and, for the full replay, C++17 with threads and unsigned 128-bit integers. Set `FLINT_PYTHON` and `CXX` if needed. From the repository root run

```sh
sh research/cyclotomic/ninth/check.sh "$(command -v gp)"
sh research/cyclotomic/ninth/check.sh "$(command -v gp)" --full
```

The first command rebuilds the local break and polynomial checks, verifies the supplied split symbols and runs all 26 Lean checks. The full command also regenerates both split-prime transcripts, including the ninth level. The field arguments and symbol calculations are outside Lean.
