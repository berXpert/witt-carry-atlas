# 13.17 · Complementary denominators and the density bound

Vela integration · `codex/vela-13-17` · fetched base `93e8aaa5fd9a2f0eadaea4ba577f2d59802ed893`

**We verified $k_8=3670$, $j_8=1229$ and the normalized square $6199$ modulo $6561$.** A finite global descent gives an arithmetic bound at all levels. The scaled bound stops growing at 6561. The equality of the pole action and torsion action at unbounded precision, and hence the proof of $u=2$, remain open.

* The [multiplicity argument](../complement/README.md) can put all the complementary action at $196927$ or move it entirely off that prime. The freedom to choose a multiplicity leaves the desired multiplier undetermined.
* The [split calculation and finite descent](../density/README.md) compute four residue symbols at $26344908181$. The two unweighted symbols certify descent. The two weighted symbols check the point coefficients $(2460,1717)$ modulo $6561$, first suggested by the height calculation. The verifier rejects all eight changes of the two leading trits. It needs no analytic scalar.
* The [26 Lean results](../densityformal/README.md) include a counting criterion. If $s$ distinct point coordinates yield at most $t$ distinct normalized discrepancy values, then $3^r\delta_r\ge s/t$ under the stated comparisons. It would suffice to prove unbounded $s/t$.
* Below we recover a trit lost by the ordinary test at primes that **themselves act nontrivially**. This gives a direct test of the action of the other denominator factors. We prove that its mean success density equals that of the split-over-torsion test and verify five examples.

## A pole carrying one trit

Write $m=3^r$, $N=3m$, $r\ge1$, $P=(-2,48)$, $Q=(-16,120)$, $x=e(P)$ and $a\equiv e(Q)/x\bmod m$. Set $S=Q-aP$. For any allowed strict lift $Z=2nS$, $n\equiv1\bmod m$, put
$$
 d=\operatorname{den} h(Z),\qquad
 c=4\left((-1)^r17x/256\bmod m\right),\qquad
 (-2)^b=d^c\bmod N
$$
as in [13.15](../compatibility/README.md#a-single-reduced-denominator). Here $h$ is the odd quotient and $b$ the predicted unsmoothed exponent. Consider good inert primes $p$ satisfying
$$
 v_3(p+1)=r,\qquad S\in mE(\mathbf F_p),\qquad p\mid d .
$$
For a full-order test also require $P$ primitive in $E(\mathbf F_p)/m$. Write $g=-p=1+sm\bmod N$, $s=1$ or $2$, $\nu=v_p(d)$ and
$$
 (-2)^{b^-}=(d/p^\nu)^c\bmod N .
$$
Since $(-2)^{m/3}=1-m\bmod N$ by cubing from the base $-2=1-3$, the exact difference is
$$
 b^- - b=sc\nu\,m/3\bmod m . \tag{1}
$$
Here $p^c$ has order three. By the [ordinary order bound](../complement/README.md#the-action-visible-at-a-single-prime), the ordinary symbol in the full torsion field kills the whole right side. We construct a corrected symbol that retains it.

## The correction from an exact tame root

Put $L=\mathbf Q(i,E[N])$. Take a Gaussian generator $T$ of $E[N]$, $B=3T$, and let $\iota$ fix $T$ and conjugate $i$. For $z\in(\mathbf Z[i]/N)^\times$ put $h_z=h([z]T)$, write $\mathrm N z=\pm4^{\ell_z}$ modulo $N$, $0\le\ell_z<m$, and let $R_z$ and $R_z^0$ be the balanced representatives of $\Re(z^{-1})$ modulo $m$ and 3 respectively. Set
$$
 U=\prod h_z^{-\ell_z R_z},\quad
 V=\prod h_z^{R_z^0},\quad
 \ell_g=t m/3,\quad t\in\{1,2\}.
$$
Here $\ell_g$ uses $g^2$ as the Gaussian norm. The [nine-point distribution](../robertnorm/README.md#removing-the-auxiliary-five) reduces $V$ exactly to the same product on $T_1=[(-3)^r]T$ of order three, since the weights depend only on the scalar modulo three. In particular
$$
 V=\left(\frac{h(T_1)}{h((1+i)T_1)h((1-i)T_1)}\right)^2.
$$
For $z_1=3y(T_1)/x(T_1)$, $D=1156$, the field equation is $z_1^8+648D z_1^4-34992D^2=0$. This follows by eliminating the coordinates using $3X^4-6DX^2-D^2=0$ and $Y^2=X^3-DX$. The [exact certificate](tame.py) gives a degree-seven polynomial $\rho(z_1)$, verifies irreducibility of the field equation and checks $\rho^3=V$ in the quotient over $\mathbf Q$. This is the unique $\iota$-fixed cube root, since $\iota$ inverts the cube roots of unity. The finite-field code reduces that specific polynomial. An arbitrary cube root after reduction could change the answer.

Write $\sigma_g$ for the real scalar $g$ on torsion. The following element is explicit:
$$
 C_g=\rho^t\prod_z h_z^{\,t(R_z-R_z^0)/3-R_z[\ell_z<tm/3]},
 \qquad C_g^m=\frac{\sigma_g U}{U}. \tag{2}
$$
Indeed $R_{g^{-1}z}=R_z$ and the weight difference is $(tm/3-m[\ell_z<tm/3])R_z$. All factors in the product are paired under $\iota$, so $C_g$ is fixed. Both $\sigma_g$ and $\iota$ commute, and $\iota$ inverts $\mu_m$. Consequently (2) gives the unique fixed root even when $m>3$.

## Complementary residue test

Let $F$ be Frobenius at $p$. Its [characteristic equation](https://math.mit.edu/classes/18.783/2013/LectureNotes15.pdf) is $F^2=-p$ since $x,-x$ cancel in the point count. Put $w^2=g\bmod N$ with $w=1\bmod m$. The involution $F/w$ has two free eigenlines exchanged by $i$. Use a generator $T$ on the negative line. Thus $FT=-wT$, and $F$ acts by $-1$ on $B$. The residue field of $L$ is $\mathbf F_{p^6}$ since $g$ has order three and $F$ conjugates $i$. Put $q=p^2$ and define
$$
 \mathcal L=\frac{U^{(q-1)/m}}{C_g},\qquad
 \mathcal M=M_{B,P}^{(q-1)/m}.
$$
Here $M_{B,P}$ is the [Miller value](../local/README.md#from-the-artin-functional-to-a-power-test) with divisor representative $[P+(0,0)]-[(0,0)]$, moved if necessary. Both symbols belong to $\mu_m$, by (2) and $M_{B,P}\in\mathbf F_q$. In particular the ordinary symbol $U^{(q^3-1)/m}=\mathcal L^3$ by taking the three conjugates and using $C_g\,\sigma_g C_g\,\sigma_g^2 C_g=1$. That norm is an $\iota$-fixed $m$th root of unity by telescoping.

For the actual exponent $k_r$, the [global point identity](../pole/README.md#global-direction-and-normalization) gives $U M_{B,W}^{k_r}=Y^m$ in $L$, with $W=P+\alpha S\bmod m$. Choose Miller representatives for this expression over $\mathbf Q(B)$, using an integral lift of $\alpha$. Both sides are fixed by $\iota$ and the root can be chosen fixed by averaging multiplicatively, since two is invertible modulo $m$. More explicitly, if $\iota Y/Y=\zeta$, replace $Y$ by $\zeta^{1/2}Y$ with the square root in $\mu_m$. As $\sigma_g$ fixes $B$, the quotient $\sigma_gY/Y$ equals $C_g$ by uniqueness. Reducing gives $\mathcal L\mathcal M^{k_r}=1$ since $S$ is divisible by $m$ at $p$. By [the Kummer displacement argument](../inert/README.md#why-an-inert-prime-detects-the-full-exponent), $\mathcal M$ has full order when $P$ is primitive. The proof needs $F^2=1$ only on $E[m]$.

Combining with (1), at each such primitive pole we get
$$
 \boxed{\quad k_r=b\bmod m\quad\Longleftrightarrow\quad
 \mathcal L\mathcal M^{b^-}=(\mathcal M^{m/3})^{sc\nu}.\quad} \tag{3}
$$
The left side of the residue equality uses the action of the complementary integer. The right side uses only the selected pole and a cubic symbol. This is a criterion. Proving its residue equality at unbounded levels is the unresolved part.

## The same arithmetic density for the corrected test

The corrected residue equality in (3) also has a meaning **without** assuming the global point identity. Drop primitivity of $P$. Retain $S\in mE(\mathbf F_p)$, choose $T$ uniformly among the generators of the negative line, and put
$$
 \Delta=U M_{B,P}^{b},\qquad J=L(m^{-1}S),\qquad
 d_*=[J(\Delta^{1/m}):J].
$$
By (1) success means $\mathcal L\mathcal M^b=1$, independent of which strict lift realizes the pole. The mean success density is
$$
 \boxed{\quad 1/d_*=\bar\delta_r\ \ge\ 3^{\min(r,8)-r}.\quad} \tag{4}
$$
Here $\bar\delta_r$ is the [arithmetic mean in the original inert family](../density/README.md#density-from-the-root-degree). The equality of the two means requires an argument since Frobenius squared now acts nontrivially on $L$.

**The coset has no shift.** Choose an $m$-division point $D_S$ of $S$. Lift the prescribed $F$ to $\widehat F$ in the absolute Galois group. Strictness modulo $m$ says its displacement at $D_S$ is in $(F-1)E[m]$. Hence $\widehat F^2$ fixes $D_S$ and acts on $J$ by the unique automorphism $\sigma$ restricting to $\sigma_g$ and fixing $D_S$. For $\xi^m=\Delta$ and any extension $h'$ of $\sigma$, the values
$$
 h'(\xi)/(\xi C_g)
$$
form a coset in $\mu_m$ of the Kummer character image $H$ on the subgroup fixing $J$. Indeed $\sigma_g\Delta/\Delta=C_g^m$. The involution $\iota$ preserves $J$ and commutes with $\sigma$ on $J$, since $\sigma$ fixes every $m$-division point of $S$ and is a real scalar on $L$. Conjugating $h'$ by a lift of $\iota$ inverts the value. Any change of $\xi$ by a root of unity cancels because $\sigma_g$ fixes $\mu_m$. Thus the coset equals its inverse. The quotient $\mu_m/H$ has odd order, so the coset is $H$ itself.

**Uniformity.** For $u=w$ a real scalar congruent to 1 modulo $m$, the same calculation as (2) makes $\sigma_u U/U$ an $m$th power. Since $FT=-wT$, $F\Delta$ is $\Delta^{-1}$ modulo $m$th powers. In fact $F$ conjugates the Gaussian coefficients, preserving the weights, $h(-X)=1/h(X)$, and the Miller class inverts by bilinearity. Also $F$ inverts $\mu_m$. Therefore the Kummer character $\chi$ of $\Delta$ on the subgroup fixing $J$ has $\chi(\widehat F\tau\widehat F^{-1})=\chi(\tau)$. Replacing $\widehat F$ by $\tau\widehat F$ for such $\tau$ multiplies the corrected value for its square by $\chi(\tau)^2$. The first coset calculation shows the initial value is in $H$, and squaring permutes $H$. Reduction identifies this corrected value with $\mathcal L\mathcal M^b$. Hence the success fraction is exactly $1/|H|=1/d_*$ for each allowed restriction to $J$. The degree is independent of the generator by Galois conjugacy. Apply [Chebotarev](https://live.ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec28.pdf#page=6) in the finite normal closure, averaging over the specified generators so the count is conjugacy invariant. The [finite descent bound](../density/README.md#passing-the-finite-bound-up-the-tower) now proves (4).

**Realizing actual poles at every level.** We can restrict (4) to the following positive-density subfamily. At the first seed $p_0=16319$, the [replay](replay.txt) checks that $2\cdot10885(Q-P)$ reduces to a pole. Here $p_0+1=1088\cdot15$. Set $D_0=1088=64\cdot17$ and prescribe the same Frobenius on
$$
 F_0=\mathbf Q(i,E[D_0^2],D_0^{-1}P,D_0^{-1}Q).
$$
This extension has degree prime to three and is unramified at 3 as in the [split construction](../onesided/README.md#a-pole-prime-with-a-primitive-residue-test-at-every-level). Its intersection with $L$ is $\mathbf Q(i)$ by total ramification at 3 over that field. The normal closure of the extensions used for the density count over $L$ adds only powers of three to the degree. Thus the extra condition imposes only inertness on the count. Both signs $s=1,2$ occur by choosing the residue of $p$ modulo $3m$ and inertness. Strictness and, optionally, primitivity are available by the [joint Kummer argument](../onesided/README.md#a-pole-prime-with-a-primitive-residue-test-at-every-level) since the two point translations range independently. The density in (4) still allows all orders of $P$.

To see that the 2- and 17-primary projections transfer, the determinant fixes $p+1$ modulo $D_0^2$, so these parts of $E(\mathbf F_p)$ are killed by $D_0$. For either rational point $V$, its translated $D_0$-division fiber records its class in $E(\mathbf F_p)/D_0$ by injectivity of the finite-field Kummer map. On the fixed subgroup of $E[D_0]$, the displacement map to $E[D_0]/(F-1)E[D_0]$ is computable using $D_0$-division inside $E[D_0^2]$ and is injective because the whole primary subgroup is killed by $D_0$. Thus the primary projections of $P,Q$ are identified with those at the seed. Choose $a\equiv1\bmod D_0$, $n\equiv10885\bmod D_0$ in addition to their strict congruences. Require $n$ divisible by the part of $p+1$ prime to $2,3,17$. The 3-primary part of $S$ vanishes by strictness at $p$ and $v_3(p+1)=r$. The resulting $Z$ specializes to the same pole. The construction uses a varying lift. If desired, [multiplicity adjustment](../complement/README.md#moving-multiplicities-and-the-exact-complementary-formula) can make $\nu\equiv1\bmod3$.

## Checks and limits

[search.py](search.py) finds actual poles by testing increasing primes $p=544mj-1<2^{43}$ with $3\nmid j$, then at most four lifts of $a$. It chooses a multiplier of the right sign by reducing the exact orbit polynomial. Division polynomials modulo $p^2$ certify $\nu=1$ with the numerator a unit. The printed pole quotient is $R(-Z)/p\bmod p$, with $h=R/(R\circ[-1])$. These five examples are chosen by direct search, independently of the seed construction above.

| $m$ | $p$ | $p^c\bmod N$ | $(d/p)^c\bmod N$ | $b^-$ | $b=k_r$ | $sc\bmod3$ |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 16319 | 4 | 1 | 0 | 2 | 1 |
| 9 | 97919 | 10 | 25 | 1 | 7 | 1 |
| 27 | 15657407 | 28 | 58 | 11 | 2 | 1 |
| 81 | 33488639 | 163 | 61 | 79 | 25 | 2 |
| 243 | 1644732863 | 244 | 85 | 56 | 218 | 1 |

[test.py](test.py) works in $\mathbf F_p[z]/((z^3-t_0)^2+1)$ with the printed field parameter $t_0$. A point of order $N$ over $\mathbf F_{p^3}$ is multiplied by $i=z^3-t_0$ to select $T$. The code checks Frobenius squared, (2), the order of $\mathcal M$, the loss of one digit in the ordinary symbol, both alternative lifts and (3). The two opposite Gaussian arguments are paired exactly. Each of the five ordinary tests accepts the complementary exponent alone. The corrected test rejects it in every case and agrees after including the cubic factor.

The new prime family supplies the same density, so its mere existence cannot increase the lower bound. Under the [signed comparison](../strictnorm/README.md#a-vector-identity-at-every-level), proving $u=2$ still requires an unbounded saving $m/d_*$, or equivalently a proof of (3)'s residue equality for primitive witnesses at unbounded levels. The density and field arguments here are outside Lean.

## Reproduce

Use Python 3.10+, `python-flint==0.9.0`, PARI/GP 2.19.1, C++17 with unsigned 128-bit integers and threads, and the pinned Lean toolchain. Set `FLINT_PYTHON` and `CXX` where necessary. From the repository root run

```sh
sh research/cyclotomic/polecarry/check.sh "$(command -v gp)"
```

This checks the split symbols through 6561, simultaneous poles through 81, corrected symbols through 243, exact tame root and Lean results. The computations certify finite inputs. The density statements also require the arithmetic arguments in the linked notes.
