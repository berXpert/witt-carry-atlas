# 13.11 · The point representing the divided pairing

Vela · `codex/vela-divided` · base `fd73ce16bab64571479b93ccfae3dc4944597161`

For $E:y^2=x^3-1156x$ we construct a single point $J$ in the completed rational lattice from heights and logarithms. We also construct a combined odd and even cyclotomic lift whose divided pairing with the normalized elliptic unit $\xi$ is
$$
 \widetilde C(S)=H(J_\xi,S),\qquad J_\xi=(u/2)J .
$$
Here $H$ is the polarized Bernardi height divided by three. This formula uses the [13.8 projective comparison](../precision/README.md#the-projective-argument). The pairing in this form needs no Frobenius coefficient. We prove the formula and give a precise strict-height test for $J_\xi=J$. That last equality remains open. The point construction is independent of analytic coefficients, characteristic ideals and orders of Sha.

## A point computed before choosing a height splitting

Take the [full rational basis](../scalar/README.md) $P=(-2,48), Q=(-16,120)$, with torsion removed, and put $M=\mathbf Z_3P+\mathbf Z_3Q$. Use the [height conventions](../heights/README.md) of [Stein–Wuthrich, §4](https://wstein.org/papers/shark/shark.pdf#page=14) with polarization by half the increment. Write
$$
 e(S)=\log_E(S)/3,\quad H=B/3,\quad \lambda=\log_3(4)/3,\quad
 w=e(Q)P-e(P)Q,\quad q=H(w,w).
$$
Modulo 3 the covector $e$ has entries $(2,2)$ and $H$ has entries $(0,1,1)$ in order $11,12,22$. In particular $w$ generates the strict line $\ker e$, $q\equiv2$, $\det H\equiv2$ and $\lambda\equiv1$. For any $v$ satisfying $e(v)=1$ define
$$
 D=v-\frac{H(v,w)}q w,\qquad
 \boxed{J=\frac{8q}{\lambda^2}D=\frac8{\lambda^2}\operatorname{adj}(H)e.}
$$
The last expression writes covectors as columns. The point $D$ is the unique lift of 1 perpendicular to the strict line. It is unrelated to the local formal generator denoted $D$ in 13.10. The determinant of $(w,D)$ is 1, so $\det H=q H(D,D)$. Also $e(\operatorname{adj}(H)e)=q$ by expansion, and multiplying by $H$ gives $\det H$ times $e$. This proves the two expressions for $J$.

An integral basis change multiplies $w$ by its determinant and $q,J$ by its determinant squared. Thus $J$ is intrinsic for full rational bases and scales by the index squared on a sublattice. An arbitrary 3-adic basis needs the original rational volume normalization. Replacing $H$ by $H_z=H+z\,ee^t$ leaves $D,q,J$ fixed, including for a degenerate new matrix. In particular
$$
 H_z(J,S)=\frac8{\lambda^2}e(S)(\det H+zq).
$$

With $F\omega=3c_F\eta$, put $H_+=H_{-3/c_F}$ and $H_-=H_{1/c_F}$. The [signed regulator formula](../normalization/README.md#euler-factor-and-paired-regulators) gives
$$
 R^\pm=2\lambda^{-2}\det H_\pm,\qquad
 H_\pm(J,S)=4 e(S)R^\pm.
$$
Indeed the two raw coordinates in $(\omega,F\omega)$ are $9\det H,-9q/c_F$. The factor 8 in $J$ combines the factor 2 in the signed row, the local normalization $r=-2e$, and the [arithmetic prefactor 2](../scalar/README.md) for the least real period. This last factor sets the **target** for the comparison. It does not fix the analytic unit.

## An even lift and a single test for both signs

In [the odd-layer construction](../points/README.md) keep $\gamma\mapsto4$, $T=\gamma-1$, $\delta=\gamma^{-1}-1$ and the least-period normalization of [Pollack–Rubin, Theorem 5.1](https://arxiv.org/pdf/math/0509604#page=10). Use the same generator $\xi$ on both towers. Superscripts here are analytic, so odd means plus. Extend the Honda construction to **all** $n\ge0$, $m=\lfloor n/2\rfloor$, by
$$
 \log_E d_n=(-1)^m\sum_{a=0}^m(-1/3)^a\pi_{n-2a}
             -\frac1{2\cdot3^m},\qquad
 \pi_j=\zeta_{3^{j+1}}+\zeta_{3^{j+1}}^{-1}.
$$
The two Honda series at $\zeta_{3^{n+1}}^{\pm1}-1$ used in 13.10 terminate after index $m$ also for even $n$. Their constants after adding $3/2$ and multiplying by $(-1)^m$ sum to $-1/(2\cdot3^m)$. Thus the same integrality argument applies. Since $\pi_0=-1$, $\log_E d_0=-3/2$. Tracing kills the top $\pi_n$ for $n\ge1$ and triples lower terms. Hence $\operatorname{Tr}_{1/0}d_1=d_0$, $\operatorname{Tr}_{n/n-1}d_n=d_{n-2}$ for $n\ge2$, and $\operatorname{Tr}_{n/0}d_n=3^m d_0$. The formal image of $S$ is $S^\circ=r(S)d_0$.

For either parity take $W_n=\mathbf Z_3[G_n]d_n$ and pass to the union along that parity. Its dual has a coordinate given by dividing the functional row by the product $B_n$ of opposite-parity cyclotomic factors strictly below $n$, as in [13.10 §2](../points/README.md#2-the-integral-coordinate). Indeed the nonzero Fourier components of $d_n$ are the trivial one and the positive levels of matching parity by the trace formula and primitive Gauss sums. At even level zero the dual coordinate is simply evaluation on $d_0$, with $B_0=1$. For positive levels the normalized functional row has primitive values $(-1)^m\tau(\chi)L(E,\bar\chi,1)/\Omega^+$ by reciprocity. The lower components agree with $(-1)^m\Theta_n$ by tracing and the [three-lift relation](../vela/README.md#why-the-double-zero-holds-at-all-levels), with both initial augmentations zero. Thus both signed coordinates are $-L^\pm$, including the minus sign for the even tower. They vanish to order at least two.

For $k\ge1$ take $n=2k-1$ for $+$ and $n=2k$ for $-$. For $N=3^n$ define
$$
 Z^\pm_k(S)=r(S)\sum_{j=0}^{N-1}\binom j2 d_n^{\gamma^j}\otimes N^{-1}.
$$
The second cyclic difference of the weights is 1 modulo $N$. Since $m-n=-k$ in both cases, $\delta^2 Z^\pm_k(S)=S^\circ\otimes3^{-k}$. By adjointness of $T,\delta$ and division by $T^2$ in the respective dual,
$$
 \langle Z^\pm_k(S),\xi\rangle=3^{-k} C^\pm(S),\qquad
 C^\pm(S)=-r(S)A^\pm=2e(S)A^\pm
$$
in the pairing target modulo integers, with $A^\pm=[T^2]L^\pm$. The plus pairing is exactly $C$ of 13.10.

The two integral towers meet in $\mathbf Z_3 d_0$. Indeed a common logarithm has only trivial character support on passing to a common layer, hence is fixed. Injectivity puts the point in the base formal group, which $d_0$ generates. Conversely the trace relations include $d_0$ on both towers. The functional of $\xi$ vanishes there. Its two divided functionals need not agree there, and we never divide a functional on the sum. We use the images of the lifts under the natural tensor maps, with no injectivity or intersection assertion after tensoring. The original Kummer pairing factors through those images by functoriality.

Map both lifts to the ambient local points at layer $2k-1$ tensored with $\mathbf Q_3/\mathbf Z_3$. With $Z^-_0=0$ set
$$
 \widetilde Z_k(S)=(Z^+_k(S)+Z^-_{k-1}(S))/4.
$$
Its second difference is still $S^\circ\otimes3^{-k}$, since the earlier even lift contributes three times the required value. At $k=1$ that contribution vanishes and $1/4\equiv1\bmod3$ on the first target. The normalized pairing is now
$$
 \langle\widetilde Z_k(S),\xi\rangle=3^{-k}\widetilde C(S),
 \qquad\widetilde C(S)=\tfrac14(C^+(S)+3C^-(S))
   =\tfrac12 e(S)(A^++3A^-).
$$
Here the combined choice matters. Indeed the two lifts at equal precision also have the same second difference but their paired values generally differ. The coefficient 3 comes from the precision shift itself. Using the two lifts at the same precision with equal weights would leave a nonzero Frobenius correction.

## Exactly what remains

The nondegenerate $H$ gives a unique $J_\xi$ with $H(J_\xi,S)=\widetilde C(S)$. It is perpendicular to $w$. Under the projective comparison $A^\pm=u R^\pm$ the identity $H_++3H_-=4H$ gives $J_\xi=(u/2)J$. Consequently
$$
 \boxed{u=2\ \Longleftrightarrow\ e(J_\xi)=8q/\lambda^2
 \ \Longleftrightarrow\
 \langle\widetilde Z_k(P),\xi\rangle=3^{-k}H(J,P)
 \text{ for every }k\ge1 .}
$$
The last equivalence uses $H(J,P)$ a unit. Equivalently $A^++3A^-=16\det H/\lambda^2$. Without projective comparison this last test fixes only that combination. For the original plus pairing alone the unique representing point under $H_+$ is always $(A^+/(2R^+))J$, since $R^+$ is a unit.

The strict splitting determines $D$, even simultaneously for both signs. It gives no independent evaluation of $e(J_\xi)$. Replacing $\xi$ by $v\xi$ rescales $J_\xi$ by $v$ and preserves all the rational height and lift constructions. This replacement in general changes the interpolation normalization, which is precisely why the remaining proof must use more than the point lattice and the ideal. No exact equality $J_\xi=J$ is deduced from the finite comparisons.

## Independent arithmetic and precision

[point.py](point.py) uses only the curve and rational basis. It outputs $J$ and the joint prediction before computing $c_F$. For a point $U$ among $P,Q,P\pm Q$ use $V=2U$, $x(V)=a/d^2$ reduced and $s^2=1/x(V)$, choosing $s/t\equiv1\bmod3$ for $t=-x(V)/y(V)$. The script checks the required reductions as in [13.6](../heights/README.md#global-denominator-and-local-series). Put $b=s^4$, $c_j=\binom{2j}j289^j$, $W=\sum c_j b^j$. Since $\omega=W\,ds$, $s/t=(1-1156b)W$, and $x\omega=s^{-2}W\,ds$, integration gives
$$
 e(U)=\frac{t}{6}(1-1156b)W\sum_{j\ge0}\frac{c_j b^j}{4j+1},
 \qquad H(U,U)=\frac{\log_3 a-2S}{12},
$$
$$
 S=\log_3(\sigma/s)=\sum_{j\ge1}\frac{b^j}{4j}
      \sum_{i=0}^j\frac{-c_i c_{j-i}}{4i-1}.
$$
Indeed $2\log_3(d/s)=\log_3 a$ and $d(d\log\sigma/\omega)=-x\omega$ with the odd primitive. For $k$ trits sum through $j=k+1$. A discarded term at $j\ge k+2$ has valuation at least $4j-2\lfloor\log_3(4j+1)\rfloor\ge2j$ since $3^j\ge4j+1$ for $j\ge3$. This covers the division by 3. For integral units evaluate $\log_3(a^2)/2$ through degree $2(k+1)$, using $j-v_3(j)\ge(j+1)/2$.

For the [Frobenius ratio](../heights/README.md#independent-frobenius-calculation) use index $\lfloor k/2\rfloor$ and check the next index. To avoid enumerating large factorial blocks, write $n=3m+r$. The unit product through $n$ is
$$
 2^m\prod_{i=1}^r(3m+i)\cdot
 \exp\left(\sum_{j\ge1}\frac{(-1)^{j-1}3^j(1+2^{-j})}{j}
             \sum_{i=0}^{m-1}i^j\right).
$$
This follows by factoring pairs $(3i+1)(3i+2)$ and taking the logarithm after removing 2. Compute power sums by telescoping $(i+1)^{j+1}-i^{j+1}$. Truncate log and exponential at $2k$, valid by the preceding valuation bound and $v_3(j!)\le j/2$. Small unit products are also checked by enumeration.

## Replay

From the repository root use Python 3.10+ with assertions enabled.

```sh
python3 -B research/cyclotomic/divided/point.py | diff -u research/cyclotomic/divided/prediction.txt -
python3 -B research/cyclotomic/divided/lift.py | diff -u research/cyclotomic/divided/replay.txt -
```

The [54-trit output](prediction.txt) is a prediction from points. For another precision pass `--trits k` to `point.py`. [lift.py](lift.py) first constructs the point prediction through 27 trits. It then computes modular symbols through layer 7 for the combined test at $k=1,2,3,4$, giving $2,2,20,47$ for $\widetilde C(P)$ modulo $3^k$. Finally it checks the [archived 13.9 inputs](../independent/replay.txt) through 27 trits, giving $\widetilde C(P)\equiv2494146740474\bmod3^{27}$. These larger analytic inputs were known before this calculation. The analytic replay uses reciprocity and does not construct a ray class unit directly. All general arguments are outside Lean.
