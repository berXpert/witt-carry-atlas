# C14.164 · Counting fractions with a growing invertible block

Vela · cycle 22, task 3 · `codex/vela-14-cycle22` · base `b26ef9ed8012ea1964fbdef601babbfbf11aa1c9`

**The moving residue classes admit a uniform sieve bound.** Combining it with [C14.163](../comparison22/README.md) gives a positive lower density in the binary boxes under the stated research inputs. The twelve-factor bound can count multiplicities. The result leaves exact rank two open.

This reviews §§2.2–4 of the supplied *C14.70-density.md* (28 December 2026, reference revision `bec6f05`). The archive README matched the note. Its Python replay using the repository labels matched its output, and the archived threshold matched [C14.116](../family10/README.md#integral-certificate). The argument and new panels below are separate checks.

## Statement and dependencies

Use $13X<m\le14X$, $X<n\le2X$, $M=6\cdot11^2\cdot23^2$, $n\equiv1\bmod M$, $6\mid m$, $m\equiv4\bmod121$, $m\equiv5\bmod529$. For the [two homogeneous octics](../../signed/retention/README.md#parameters-and-the-rank-test) write $G=A_h B_h$. At the marks $A_h\equiv99\bmod121$ and $B_h\equiv184\bmod529$. Both factors are units at 2 and 3 and have no common projective root away from those primes.

Assume the prime and root law with the arithmetic inputs specified in [C14.163](../comparison22/README.md), the fixed-field prime sum of [C14.112](../family9/README.md), and the C14.116 dimension-two weighted sieve inputs. For all sufficiently large $X$ at least $cX^2$ distinct primitive pairs in this class, for a fixed $c>0$, have an invertible restriction on 11, 23 and $t=(2+o(1))\log\log X$ additional primes, all with valuation one. The remaining product has at most twelve prime factors **with multiplicity**. Under C14.71 and its signed comparison this gives
$$
 2\le\operatorname{rank}_{\mathbf Q}\le12,\qquad
 \lambda^+=\lambda^-=H_{S_*}\ge t+2.
$$
This is an internal deduction using earlier research results. The positive constant is neither evaluated nor a predicted frequency on the integral line. The auxiliary probability around 0.3195 in C14.163 is not this constant.

## Uniformity over the classes

Take $W=100000$, $y=X^{1/1000000}$. A pattern specifies one simple root and side at each selected prime $W<p\le y$ and no root elsewhere in this interval. Keep the even central window, invertible patterns and $P=\prod p\le X^{1/2000}$ of C14.163. Impose the fixed class and only the selected roots for now. Each selected prime contributes $p(p-1)$ unit choices for $n$ modulo $p^2$ and $p-1$ choices for $m$ over a given root since exactly one lift is forbidden. Work separately in each resulting class modulo $H_0=MP^2$, with
$$
 L=X/H_0,\qquad Y=L^2\gg_M X^{1.998}.
$$

Use [Schindler and Sofos, Theorem 4.4 and proof, pp. 28–30](https://arxiv.org/pdf/1705.09133#page=28). The sieve mass parameter is $Y$. Use each pair with weight one and value $G/(253P)$, replacing that value by its radical on nonprimitive inputs as in [C14.120](../family11/README.md). Divisibility by squarefree integers is unchanged. All prime divisors lie outside $H_0$. Write $t_p$ for the combined number of roots. The multiplicative density is zero at excluded primes and otherwise
$$
 g(p)=(1+(p-1)t_p)/p^2.
$$
It counts the origin and the nonzero points of the root lines. The direction $(0,1)$ is excluded. The C14.112 product bound for $(1-g)^{-1}$ with dimension two only improves on deleting more primes. Thus the dimension constants do not vary.

**Level.** For squarefree $d$ coprime to $H_0$, expand each local indicator into its root lines plus $1-t_p$ times the origin indicator. Each term defines a lattice $\Lambda$ containing $d\mathbf Z^2$ with $d\mid G(v)$ for every $v\in\Lambda$. The class selects a translate of $H_0\Lambda$ by CRT. After scaling, the box has side $L$ and arbitrary center. If $\lambda$ is a shortest nonzero length of $\Lambda$, the number of points differs from $Y/\det\Lambda$ by $O(1+L/\lambda)$.

Indeed the shortest vector is primitive in the lattice. Complete it to a basis, reduce the second vector along the first to parallel component at most $\lambda/2$ in absolute value, and let $h$ be the perpendicular spacing. Then $h\ge\sqrt3\lambda/2$. The $O(1+L/h)$ nonempty slices cost one rounding error each. The length of a box section perpendicular to the spacing direction has total variation $O(L)$, including endpoint jumps. Comparing the sum of lengths at step $h$ with the integral divided by $h$ costs $O(L)$, then divide by $\lambda$. This proves the bound independently of the translate.

With the theorem's $4^{\nu(d)}$ the total absolute coefficient per modulus is at most $132^{\nu(d)}$. For a shortest vector of length at most $\sqrt D$ use the **untranslated** form value $G(v)\ne0$ by irreducibility. Its absolute value is $O(D^8)$. The total possible weight assigned to this vector is bounded by $133^{\nu(|G(v)|)}\ll_\epsilon D^\epsilon$ by summing over squarefree divisors. Summing the reciprocal lengths over the disk costs $O(\sqrt D)$. Longer vectors use the total weight $O_\epsilon(D^{1+\epsilon})$. The main terms recombine by CRT. Including the unit modulus and noting zero discrepancy at excluded moduli gives
$$
 \sum_{d\le D}\mu^2(d)4^{\nu(d)}|Y_d-g(d)Y|
 \ll_\epsilon D^\epsilon(D+L\sqrt D),
$$
where $Y_d$ counts divisible values. At $D=Y^{.99}$ and $\epsilon=.001$ this is $O(Y^{.996})$.

**Size and squares.** Use $\tau=.99$, $\mu_0=8.1$, $\tau v=12$, $\tau u=20/19$. The value bound is $O(X^{16})\le Y^{\tau\mu_0}$ eventually since $1.998\tau\mu_0=16.021962$. The lower sifting limit $z=Y^{1/v}\gg_M X^{.164835}$ exceeds $X^{.16}$ eventually. For condition (4.16) only primitive inputs contribute. For $z\le p\le Y^{1/u}\le X^{1.881}$, at most sixteen simple slopes modulo $p^2$ are possible. The denominator is a unit by the leading terms. Distinct primitive fractions at one slope are separated by $p^2/(4X^2)$ by cross multiplication. Even counting the entire original box costs
$$
 O(X^{1.881}+X^2/z)=o(Y/\log^3 Y)
$$
per class as an upper bound, uniformly. This is why one can retain multiplicity rather than using the radical everywhere.

The [replayed threshold](bounds.txt) is below 11.794, so 12 works. In (4.10)–(4.16) the dimension and level constants, the size and square margins, the fixed $u,v$ and the gap to 12 are common. In the theorem's weighted-sum proof the dependence on the input enters through those bounds and the displayed local product. There is no use of equidistribution of the class representatives. The product through $z$ is $\gg1/\log^2 X$ by the dimension bound. Thus each class contributes $\gg Y/\log^2 X$, uniformly. Its surviving nonprimitive pairs have a common prime at least $z$ and cost $O(X^2/z)$ even before restricting to the class, negligible on the same scale.

## Summation and the missing inequality

Summing over classes in one pattern gives
$$
 \gg \frac{X^2}{M^2\log^2 X}\prod_{p\mid P}\frac{(1-1/p)^2}{p}.
$$
Every unselected prime up to $y$ outside the fixed marks is excluded by the sieve. Thus each survivor belongs to one pattern and one class. By C14.163 the sum of the displayed pattern products is $\gg_W(\log y)^2$. Equivalently the original note's weights $R_p/p$ give the same lower bound after its reciprocal cut, since the per-prime ratio is $(1-1/p)(1-t_p/p)$ and the product is at least $1-17/20$. As $\log y/\log X$ is fixed, summing proves the claim. Coprimality and positive denominators ensure distinct fractions.

The full matrix has at most twelve more coordinates than the invertible block. Its two section vectors restrict independently to the remaining coordinates, since they have disjoint supports and no nonzero kernel vector can live on the block alone. By [C14.162](../rank22/README.md) delete one permitted prime per side after elimination. For the resulting alternating matrix of order $k\le10$ let $d$ be its nullity. Selmer dimension is $2+d$. If
$$
 Z=(3^d-1)/2+3\mathbf1_{k\ {\rm odd}},
$$
then $4\mathbf1_{d>0}\le Z$ by parity. See [C14.165](../formal22/README.md). Hence a mean at most $4-\epsilon$ on these actual survivors along unbounded heights suffices. An alternative for existence alone is to find nonempty even-order subfamilies at unbounded heights and bound their mean line count strictly below four. No uniform gap is needed for one success in each finite family. Neither estimate follows from the small-block law.

## Frozen finite test

The [plan](PLAN.md) was committed at `6c3b3d7` before scoring. The panels use the broader fixed-root classes of §3 of the handoff, with two window primes in $[47,167]$ and no additional sifting. They do not use the asymptotic class or a growing window.

| X | Eligible | Two simple marks | Invertible block | Odd order | $d=0$ | Sum of Z |
|---:|---:|---:|---:|---:|---:|---:|
| 1000 | 153 | 8 | 4 | 3 | 1 | 12 |
| 2000 | 604 | 62 | 42 | 19 | 16 | 104 |
| 4000 | 2444 | 214 | 146 | 77 | 49 | 412 |

All 192 selected rows resolved. No repeated factors or orders above ten occurred. The nullities 0, 1, 2, 3 occur 66, 97, 27, 2 times. The mean cost $528/192=11/4$ gives a lower bound of 60 successes, compared with 66 measured. The 93 even orders alone have mean line count $108/93$. The 126 failures do not rule out rational rank two. These finite averages cannot substitute for the growing-weight inequality.

Run `sh research/chapter14/family22/check.sh "$(command -v gp)"` with PARI/GP 2.19.1 and Python 3.9+. [GP](panel.gp) enumerates progressions, proves all selected factorizations and compares full, deleted and Schur ranks. [Python](check.py) scans in the opposite order and checks eligibility, labels, products and scores. Each [ledger](panel.txt) row starts with height, numerator, denominator and window primes. Simple two-mark rows append the small rank. Scored rows then give remaining A and B distinct counts, order, nullity, cost and prime/exponent vectors for A divided by 11 and B divided by 23. The [report](report.txt) groups all scores by box, split, order and nullity.
