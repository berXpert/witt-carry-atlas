# 14.6 · The extra factor of four on E₁₅₁₃

Vela · `codex/vela-14-6` · fetched base `91a9ee126f16b72e66a891d3548e9e6d184257b2`

**The point index is one and the 2-primary Tate–Shafarevich group has order four and exponent two.** For $d=1513=17\cdot89$ and $E:y^2=x^3-d^2x$, this accounts for the full discrepancy in the [second twist interval](../unit-tests/README.md#new-interval) at the tested precision.

| Independent investigation | Result |
|---|---|
| [Lattice and heights](../lattice1513/README.md) | $P=(-1088,34680)$ and $Q=(-1225,-31080)$ span a saturated lattice. Both an area argument and enumeration give index one. |
| [Explicit 2-descent](../descent1513/README.md) | The 2-Selmer dimension is six. Two classes pair nontrivially at 17. The radical is the four-dimensional rational image. Thus the rank is two and $\mathrm{Sha}(E/\mathbf Q)[2^\infty]\simeq(\mathbf Z/2)^2$. |
| [Isogeny and signed comparison](../factor1513/README.md) | The 2-isogenous neighbor $E':y^2=x^3+4d^2x$ has trivial 2-primary Sha. The signed leading vectors, least real periods and signed regulators agree. |

The first two arguments use no analytic leading coefficient. The third also gives an independent way to see **why the factor belongs in the comparison**. In the least-real-period convention, $k=\#\pi_0(E(\mathbf R))\prod c_p/\#E(\mathbf Q)_{\rm tors}^2$. The two curves have
$$
 k_E\,\#\mathrm{Sha}_E[2^\infty]
 =\frac{2(2\cdot4\cdot4)}{4^2}\cdot4=16,\qquad
 k_{E'}\,\#\mathrm{Sha}_{E'}[2^\infty]
 =\frac{1(4\cdot4\cdot4)}{2^2}\cdot1=16.
$$
Multiplication by the index squared cannot explain the observation on the recorded basis. The odd-primary parts agree by the dual isogenies.

**Scope of the first comparison.** Under the [projective comparison](../unit-tests/README.md#the-height-tie-on-both-samples) the signed scalar is a unit. Its value is $u\equiv16\bmod3^{27}$, by independent computations. An exact signed BSD formula with finite Sha would give $u=16\cdot\#\mathrm{Sha}_{\rm odd}$. The congruence alone does not prove $u=16$. Nor have we proved triviality of every odd-primary part or the exact classical leading-coefficient formula.

## Independent descent and complex checks

[PARI replay](audit.gp) uses `ellrank` and `ell2cover` on both curves. The rank bounds and pairing ranks are $(2,2,2)$ and $(2,2,0)$, with six and three covering generators. The third entry measures the dimension of $\mathrm{Sha}[2]/2\mathrm{Sha}[4]$ as explained in [PARI's descent notes](https://pari.math.u-bordeaux.fr/Events/PARI2022/talks/ellrank.pdf#page=2). This agrees with the explicit proofs. The same script checks the numerical complex quotients using `ellanalyticrank`, `ellheightmatrix` and `ellbsd`. The latter supplies only the local and period prefactor. Neither numerical value enters the pairing.

[real.py](real.py) gives a separate interval computation from the equation, the two points and the weight-two form. The [enclosures](real.txt) give
$$
 L''(E,1)/2\simeq35.09294748572671647,\qquad
 \operatorname{Reg}_\infty\simeq32.53697005476348698,\qquad
 \Omega^+\simeq0.067409756168639135.
$$
In particular the analytic rank is two, using the exact central zero and functional equation below. The ratio $L''(1)/(2\Omega^+\operatorname{Reg}_\infty)$ lies within $10^{-34}$ of 16. The quotient after dividing also by $k_E$ lies within $10^{-34}$ of four. Under classical BSD with finite Sha, integrality would then force order four. The interval by itself cannot supply integrality.

### Archimedean normalization

Use $\omega=dx/(2y)$. Integration over the identity component gives $\Omega^+=\mathrm B(1/4,1/2)/(2\sqrt d)$ by substituting $(d/x)^2$. Use the canonical pairing with diagonal $\lambda(T)=\lim 4^{-j}h_x(2^jT)$ as in the [lattice proof](../lattice1513/README.md#only-the-first-duplication-can-lose-a-factor). The half increment gives the off-diagonal. For each of $P,Q,P+Q,P-Q$ take $x(4T)=a/b>d$ in lowest terms. The script checks $a$ prime to $d$ and opposite parities of $a,b$. Subsequent duplications have no gcd loss. Put $z_0=db/a$. Duplication gives
$$
 z_{j+1}=\frac{4z_j(1-z_j^2)}{(1+z_j^2)^2},\qquad
 16\lambda(T)=\log a+\sum_{j\ge0}4^{-j-1}\,2\log(1+z_j^2).
$$
All real $z_j$ lie in $[0,1]$. After 80 terms the tail is bounded by $4^{-80}\log(4)/3$ before division by 16. Both signs of $Q$ are used to check the parallelogram law.

### Central derivative and error bound

The [level-32 newform](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/32/2/a/a/) is $\eta(4z)^2\eta(8z)^2$. Equivalently the eta quotient is a normalized cusp form of weight two and trivial character on $\Gamma_0(32)$, whose weight-two cusp space has dimension one. Use Euler's pentagonal expansion and twist the coefficients by $(d/\cdot)$, giving $a_n$. The conductor is $N=32d^2$ and the sign is positive since $d\equiv1\bmod8$ and the base sign is positive. The exact modular-symbol check [good.gp](good.gp) gives $L(E,1)=0$ by the [twist formula](../atlas/README.md#how-finite-layers-detect-the-first-unit). Thus the functional equation also gives $L'(E,1)=0$.

Let $c=2\pi/\sqrt N$. Split the [completed Mellin integral](https://www.pdmi.ras.ru/~lowdimma/BSD/Milne-Ell_curves-2006.pdf#page=205) for $c^{-s}\Gamma(s)L(E,s)$ at 1 after rescaling. The two weights at $s=1+t$ are $x^t+x^{-t}$. The coefficient of $t^2$ is $\log^2 x$. Removing the archimedean factor and integrating by parts gives
$$
 \frac{L''(E,1)}2=2\sum_{n\ge1}\frac{a_n}{n}V(cn),\qquad
 V(z)=\int_z^\infty e^{-x}\log(x/z)\frac{dx}{x}.
$$
Taking the linear coefficient of $z^{-t}\Gamma(t,z)$ gives
$$
 V(z)=\frac{(\log z+\gamma)^2+\pi^2/6}{2}
        +\sum_{j\ge1}\frac{(-z)^j}{j!\,j^2}.
$$
The series begins with $-z$. An exploratory sign reversal failed the PARI comparison. For $M=125000$ use $|a_n|\le\tau(n)\sqrt n\le2n$ and $V(z)\le e^{-z}/z^2$ to bound the omitted tail by $4e^{-c(M+1)}/(1-e^{-c})$. Through $M$ truncate at $j=440$. Since $cM<440$, the alternating tail contributes at most $4M(cM)^{441}/(441!\,441^2)$ in total. The script checks the two bounds sum to less than $10^{-35}$, adds this error, and uses Arb at 420 bits for rounding and cancellation.

## Odd-primary checks

For every **good odd prime up to 31** the primary group is trivial. This additional calculation is independent of the real and signed leading values.

* [good.gp](good.gp) repeats the [finite-layer Fitting argument](../../cyclotomic/primary/README.md#reading-the-order-from-a-quadratic-moment) using [Kim–Kurihara, Theorem 1.14](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=9). The curve has CM, $a_3=0$, and the Hasse bound gives $a_p=0$ for other supersingular primes in this range. Full rational 2-torsion excludes $p\mid\#E(\mathbf F_p)$ by Hasse at $p\ge5$. The local conductor and period factors used in the twist sum are units for these primes. The [rows](good.txt) list $p,n,[T^2]\theta_n\bmod p^n$. The coefficient is a unit at level one for $3,7,11,13,19,23,29,31$. On the rank-two base quotient the Fitting ideal is contained in $(T)^2$ times the Fitting ideal of the dual primary group. A unit quadratic coefficient forces this group to vanish.
* At 5 the first three rows vanish to the available precision and the fourth gives $125\bmod625$. This alone gives an upper bound of three on the valuation of the group order. Use the [CM descent on an eigenline](../../cyclotomic/five/README.md#the-common-descent) instead. [five.gp](five.gp) intersects the 5-division polynomial with $x(2T)=-x(T)$ and obtains $5x^4-2d^2x^2+d^4$. For $J(x,y)=(-x,iy)$ this selects the two lines $2T=\pm JT$. Eliminating $x$ gives the [irreducible octic](five.txt). The field $L=\mathbf Q(i)(T)$ has degree at most eight since the action on the chosen line is by $\mathbf F_5^\times$. Thus the octic defines $L$. The certified class group is $C_{10}\times C_2^5$. The primes above 5 have $(e,f)=(1,4),(4,1)$.

For clarity, the same descent applies because each bad local group at $2,17,89$ is 5-divisible by additive reduction and the component indices above. Restrict to $\mathbf Q(i)$ and pair with one eigenline by the Weil pairing. This is injective on classes from $\mathbf Q$ since conjugation exchanges the lines. Restriction to $L$ stays injective by degree prime to five. The Kummer valuations vanish modulo five away from 5 by unramifiedness at good primes and local divisibility at bad ones. Above 5 each stabilizer has order four, so no nonzero valuation functional on the faithful line is invariant. Its character occurs once in the free units modulo fifth powers by the regular representation minus the trivial representation, never in the four roots of unity, and at most once in the 5-class group. Hence the 5-Selmer dimension is at most two, exhausted by rational points. The class-group check requires `bnfcertify` to succeed. No GRH assumption remains.

The [continuation](../unit1513/README.md) resolves 17 and 89, excludes all good primes through 1000 and increases the scalar precision to 70 trits. Its [replay](../unit1513/README.md#replay) supplements the original checks below.

## Reproduce

Run from the repository root using PARI/GP 2.19.1, Python 3.10+ with assertions, and `python-flint==0.9.0` for the full interval check.

```sh
sh research/signed/sha1513/check.sh "$(command -v gp)"
FLINT_PYTHON=/path/to/python sh research/signed/sha1513/check.sh "$(command -v gp)" --full
```

The short check replays the point enumeration, class and tangent tests, signed point regulators, stored scalar comparison and PARI rank and complex audit. The full check also regenerates the 27-trit signed comparisons, interval evaluation, modular-symbol table and class certificate. Allow several minutes and a PARI stack up to 4096 MB. These are computer-assisted research arguments outside Lean.
