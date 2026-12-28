# Cycle 3, task 2 · Excess two at conductor 4720

Vela · `codex/vela-14-comparison3` · reviewed base `36a6a103c44a2a9a380b4c3952a7710a1698dd97`

**C14.87.** For $E:y^2=x^3-22x-189$, the full split and Tamagawa weights both equal one. The rational unramified group $U_0$ has dimension two. Both signed analytic degrees are three, and so are both residual signed dimensions. This realizes the nonzero branch of [C14.80](../comparison2/README.md). The calculation of $U_0$ uses only the first integral row, a point and parity. It precedes the signed degree calculation.

## Local hypotheses

The [GP certificate](check.gp) gives $\Delta=-2^4\cdot5^6\cdot59$ on the minimal model, conductor $4720$, $a_3=0$ at good reduction, and root number $-1$.

| Prime | Reduction | Rational Tamagawa number | Contribution |
|---|---|---:|---|
| 2 | II | 1 | none |
| 5 | split $I_6$ | 6 | $3^{v_3(24)-1}=1$ |
| 59 | split $I_1$ | 1 | none |

Thus $P=B=\{5\}$ in the [prime-set audit](../comparison1/README.md). At 59 Tate inertia supplies a full unipotent subgroup since the minimal discriminant valuation is one. Local irreducibility at 3 supplies a conjugate with a different fixed line modulo 3. The two lines lift to a basis, giving both elementary unipotent subgroups. Together with cyclotomic determinant this gives [full 3-adic image](../../signed/fixedrank/README.md#an-infinite-rank-two-family).

For the real modular symbol use twice the PARI plus vector. It is integral on the generators and evaluates to $-1$ on the closed path from infinity to $17/4720$. By the [primitive period comparison](../../signed/lowerreview/README.md#2-lattice-and-degeneracy-maps) it gives the Mazur–Tate rows up to a 3-unit and generator convention. In particular valuations at a primitive cube root are unchanged.

## Certifying the rational group

Write $u=\dim_{\mathbf F_3} U_0$ with Kummer condition at 3 and unramified conditions away from 3.

* **Lower bound.** At 11 the group has order 12 and $4(11,30)=(0,8)$ after reduction. Hence $(11,30)$ is not three times a rational point. Its Kummer class is unramified at 5 since $3\cdot11^2-22\equiv1\bmod5$ makes the reduction smooth. The smooth subgroup is 3-divisible over the maximal unramified extension. At the remaining places away from 3 the [component test](../../signed/boundsreview/README.md#all-reduction-types) identifies Kummer and unramified conditions. Thus $u\ge1$. The ordinary dimension is odd by the root number and [C14.80, steps 1–2](../comparison2/README.md#c1480--test-before-comparing-degrees). Changing one local line makes $u$ even. Hence $u\ge2$.
* **Restriction.** Put $L_1=\mathbf Q(\zeta_9)^+$ and $G=\operatorname{Gal}(L_1/\mathbf Q)$. At 5 the extension is unramified cubic since $h_5=1$. Thus the [unramified local obstruction dies](../../signed/boundsreview/README.md#split-multiplicative-case-checked-directly) there. Ordinary Kummer conditions persist elsewhere. Restriction embeds $U_0$ into $\operatorname{Sel}_3(E/L_1)^G$ since $E(L_1)[3]=0$. This vanishing also identifies the ordinary 3-Selmer group with the 3-torsion of the ordinary $3^\infty$-Selmer group.
* **Upper bound.** Let $X$ be the latter $3^\infty$-Selmer group's Pontryagin dual over $R=\mathbf Z_3[G]$. For a generator $\gamma$ set $\mathfrak m=(3,\gamma-1)$. By duality $u\le\dim X/\mathfrak m X$. Send $\gamma$ to a primitive cube root $\zeta$ in $\mathcal O=\mathbf Z_3[\zeta]$. The first row at powers of 4 modulo 9 is $(3,0,-3)$. By [Kim–Kurihara, Theorem 1.14(ss)](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=9) and base change of zeroth Fitting ideals,
  $$
  3(1-\zeta^2)\in\operatorname{Fitt}_{\mathcal O}(X\otimes_R\mathcal O).
  $$
  The left side has valuation three for uniformizer $\zeta-1$ (norm 27). Over this discrete valuation ring the specialized module therefore has length at most three. Reducing it modulo the uniformizer gives $X/\mathfrak m X$, so $u\le3$.

Consequently **$u=2$**. A row reduced modulo 3 would have been zero and lost the upper certificate. Neither a signed characteristic equality nor a rank assumption was used.

## The signed comparison

At layer 2 the first nonzero coefficient modulo 3 of the row in $Y=1+T$ is 1 at raw degree 5. At layer 3 it is 1 at degree 9. Subtract the opposite degrees 2 and 6 to obtain $\lambda^-=\lambda^+=3$. The primitive precisions after division are 4 and 12 respectively by [C14.78](../../signed/lowerreview/README.md#3-relative-normalization-and-the-precision-test), both strictly above 3. Thus each full analytic excess is two. Apply [C14.61 and the signed inequality](../../signed/boundsreview/README.md#statements) separately on each sign:

$$
2=u=\dim K_s^\Gamma\le\dim K_s=\kappa_s-H_P\le\lambda^s-H_P=2.
$$

This shows equality here. Failure to find a smooth point on another curve would leave its lower certificate missing. A strict gap at excess two would require proving $U_0=0$ under the same comparison hypotheses.

## Replay and scope

Run from the root with PARI/GP 2.19.1 and Python 3.9.6 with assertions enabled. Substitute a local executable for the GP path as needed.

```sh
/tmp/witt14gp/gp -fq -s 512M research/chapter14/comparison3/check.gp
/tmp/witt14gp/gp -fq -s 256M research/chapter14/comparison2/check.gp
sh research/signed/lowerreview/check.sh
```

The first check uses layers 1–3. The [1474 control](../comparison2/README.md) returned raw orders 2 and 4 with augmentation $-3$. The [6838 control](../comparison1/README.md#the-6838-control) matched its full transcript through layer 5 including 11,088 upper edges. No Fourier accumulators were used. The checks do not establish the external theorems, and this argument is outside Lean.

An initial semistable screen with $a_1=1$, $a_2\in[-1,1]$, $a_3$ **as a model coefficient** in $\{0,1\}$, $|a_4|\le160$, $|a_6|\le300$ and conductor at most 6000 found no simultaneous hit with trace zero, negative sign, one weight-one mark and an $I_1$ prime. A 15000 cutoff exhausted the GP stack and was abandoned. Allowing additive reduction, the successful lexicographic screen used $a_1\in\{0,1\}$, the same second and third coefficients, $|a_4|\le100$, $|a_6|\le200$, conductor at most 5000, no extra Tamagawa marks and a smooth point candidate from `ellratpoints(E,100)`. It stopped at the first simultaneous hit. The certificate replays only the witness. There is no minimality or unbounded-family claim.
