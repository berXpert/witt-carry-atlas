# Cycle 2, task 2 · A parity test for the rational unramified group

Vela · `codex/vela-14-comparison2` · reviewed base `66c214da9de19b35d6b8de25944065587bdbbb7b`

**Analytic excess one forces algebraic excess one** for the matching full sets and signed inequality of [cycle 1](../comparison1/README.md). This includes $d_0\le\#P$. At conductor 1474 the ordinary rational 3-Selmer group vanishes while the rational unramified group has dimension one.

## C14.80 · Test before comparing degrees

Take $E/\mathbf Q$ good at 3 with $a_3=0$. Keep $P=\{\ell\ne3:3\mid c_\ell\}$, $H_P=\sum_P 3^{v_3(\ell^2-1)-1}$ and $d_n=\dim_{\mathbf F_3}\operatorname{Sel}_3(E/L_n)$ in the real cyclotomic tower of degree $3^n$. Write $u=\dim U_0$ for the dimension with the Kummer condition at 3 and **unramified** conditions everywhere else at finite primes. Replacing a local space can introduce classes, so testing only ordinary classes with trivial ramification can miss the whole group.

1. Apply [Mazur–Rubin, Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf#page=6) to the ordinary and unramified structures on $E[3]$ with its Weil pairing. Both are self-dual. At $\ell\ne3$ the unramified space is isotropic by residue-field cohomological dimension and has half the local dimension. By the [C14.60 local calculation](../../signed/boundsreview/README.md#all-reduction-types), the Kummer space modulo its intersection with the unramified space has dimension one on $P$ and zero elsewhere. The structures agree at 3 and infinity. Thus $u\equiv d_0-\#P\pmod 2$.
2. There is no 3-torsion in any $L_n$ by the [local valuation test](../../signed/boundsreview/README.md#the-local-condition-at-three). Hence [Mazur–Rubin, Proposition 2.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf#page=7) gives $d_n$ the parity of the ordinary $3^\infty$-Selmer corank. Over $\mathbf Q$, [Dokchitser–Dokchitser, Theorem 4.19](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf#page=28) gives $(-1)^{d_0}=w(E)$. No finiteness of the Tate–Shafarevich group or parity assumption on rational rank enters.
3. For either finite signed analytic degree the [Fricke calculation](../../signed/excess/README.md#the-parity-obstruction) gives $(-1)^{\lambda^s}=w(E)$. Each weight is odd. Therefore
   $$
   u\equiv\lambda^s-H_P\pmod 2.
   $$

Now take $P$ equal to the full eligible split multiplicative set and lower every mark, so $H=H_P$. If $\lambda^s-H=1$, the test proves $u$ odd **before** any image hypothesis. With [C14.61 and the signed inequality](../../signed/boundsreview/README.md#statements),

$$
1\le u=\dim K_s^\Gamma\le\dim K_s=\kappa_s-H\le\lambda^s-H=1.
$$

Here we use full 3-adic image for the [integral comparison](../../signed/boundsreview/README.md#analytic-comparison-and-signs), or one must supply that inequality separately. The other sign has the same fixed space, hence also positive excess under its comparison. Equality for that sign follows if its analytic excess is one too. An omitted or additive contribution requires subtracting the [weight correction](../comparison1/README.md#what-each-comparison-counts) first. Within $d_0\le\#P$, the boundary $d_0=\#P$ is impossible for matching sets and analytic excess one.

**Larger gaps.** [Dokchitser–Dokchitser, Corollary 4.15](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf#page=26) applied at each cubic step gives $d_n\equiv d_0\pmod2$ by step 2. For finite $\kappa_s$, [C14.60](../../signed/boundsreview/README.md#ordinary-dimensions-versus-signed-dimensions) gives $d_n=b_n+\kappa_s$ eventually on the admitted parity. The opposite factor degree $b_n$ is even, so any finite gap $\lambda^s-\kappa_s$ is even. This does not force equality at analytic excess two. There the next test is whether $U_0$ vanishes. If nonzero its dimension is at least two and forces equality. If zero, C14.61 forces $K_s=0$. This dichotomy does not assert that a strict gap occurs.

## C14.81 · A case below the count

The [GP check](check.gp) takes $[1,-1,1,-13,-11]$ with $\Delta=2^6\cdot11\cdot67$ coprime to $c_4$, conductor 1474, root number $+1$ and traces $(1,0,-1,-1)$ at $(2,3,11,67)$. The split $I_6$ at 2 gives $P=\{2\}$ and $H=1$. The $I_1$ at 11 gives full image by the [Tate inertia argument](../../signed/fixedrank/README.md#an-infinite-rank-two-family).

The real PARI symbol is integral on the path generators and takes value 1 on the closed path from infinity to $5/1474$. This verifies primitivity. The [upper-level period comparison](../../signed/lowerreview/README.md#2-lattice-and-degeneracy-maps) identifies its scale up to a 3-unit. The rows at powers of 4 modulo 9 and 27 are

$$
(-1,-1,-1),\qquad (2,0,2,1,1,2,0,2,-1).
$$

The first nonzero coefficients modulo 3 in $Y=1+T$ occur at raw degrees 2 and 4. Subtracting 0 and 2 gives $(2,2)$ by [C14.78](../../signed/lowerreview/README.md#3-relative-normalization-and-the-precision-test), with compatible lengths 3 and 7. These are excesses $(1,1)$.

To certify the ordinary dimension, retain the **integral** first row. Apply [Kim–Kurihara, Theorem 1.14(ss)](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=9) at layer one. The [Mazur–Tate row](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=5) has augmentation $-3$ up to a 3-unit. Base change of the zeroth Fitting ideal by augmentation puts this value in the Fitting ideal over $\mathbf Z_3$ of the coinvariants of the ordinary $3^\infty$-Selmer dual. These coinvariants have length at most one. Their dual is the invariant subgroup upstairs, containing the rational 3-Selmer group by restriction and the Kummer sequence since $E(L_1)[3]=0$. Thus $d_0\le1$. Root number $+1$ forces $d_0=0$ by step 2. The unramified class proved above therefore lies outside the ordinary group.

At [6838](../comparison1/README.md#the-6838-control), $d_0=2$, $\#P=1$ and both degrees are 2. The same test gives $u=1$ in agreement with the earlier lower bound.

## Replay and scope

Run from the root with PARI/GP 2.19.1 and Python 3.9.6 with assertions enabled.

```sh
/tmp/witt14gp/gp -fq -s 256M research/chapter14/comparison2/check.gp
sh research/signed/lowerreview/check.sh
```

Substitute the local GP executable as needed. The expected first output is the pair of rows above followed by `[2, 4, -3]`. The 6838 control compares layers 0–5 and all 11,088 upper edges with the [saved transcript](../../signed/lowerreview/replay.txt). Neither check uses Fourier accumulators. The GP script verifies the witness only. Discovery stopped at the first hit in lexicographic order on $[1,a,b,c,d]$ with $-1\le a\le1$, $0\le b\le1$, $|c|\le30$, $|d|\le50$, screening semistable models of conductor at most 2000 with trace zero, positive sign, one weight-one mark and an $I_1$ prime. No minimality claim is intended. The parity and Fitting steps are research arguments using external results, outside Lean. These examples give no sequence for C14.70.
